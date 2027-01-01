"""Verify an existing Qwen release offline using Python 3.11 or newer.

Run with a local directory for Qwen/Qwen3-4B-Instruct-2507 at REVISION.
Reads file hashes and safetensors header metadata only. Requires no ML library.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path

REVISION = "cdbee75f17c01a7cc42f958dc650907174af0554"
INDEX = "model.safetensors.index.json"


def require(test, what):
    if not test:
        raise ValueError(what)


def architecture(config):
    require(config["model_type"] == "qwen3" and config["tie_word_embeddings"]
            and not config["attention_bias"], "unexpected architecture")
    width = config["hidden_size"]
    head = config["head_dim"]
    query = head * config["num_attention_heads"]
    value = head * config["num_key_value_heads"]
    inner = config["intermediate_size"]
    shapes = {"model.embed_tokens.weight": [config["vocab_size"], width],
              "model.norm.weight": [width]}
    block = {
        "input_layernorm": [width], "post_attention_layernorm": [width],
        "mlp.gate_proj": [inner, width], "mlp.up_proj": [inner, width],
        "mlp.down_proj": [width, inner], "self_attn.q_proj": [query, width],
        "self_attn.k_proj": [value, width], "self_attn.v_proj": [value, width],
        "self_attn.o_proj": [width, query], "self_attn.q_norm": [head],
        "self_attn.k_norm": [head],
    }
    for i in range(config["num_hidden_layers"]):
        for key, shape in block.items():
            shapes[f"model.layers.{i}.{key}.weight"] = shape
    return shapes


def verify(directory):
    pins = json.loads(Path(__file__).with_name("qwen3-4b-release.json").read_bytes())
    require(len(pins) == 11, "unexpected inventory")
    for name, digest in pins.items():
        require(Path(name).name == name, "invalid filename")
        with (directory / name).open("rb") as source:
            require(hashlib.file_digest(source, "sha256").hexdigest() == digest, name)
    index = json.loads((directory / INDEX).read_bytes())
    weights = index["weight_map"]
    shapes = architecture(json.loads((directory / "config.json").read_bytes()))
    require(set(shapes) == set(weights), "index keys")
    shards = set(weights.values())
    require(len(shards) == 3 and shards <= pins.keys(), "shards")
    seen = set()
    payload = disk = 0
    for part in sorted(shards):
        path = directory / part
        with path.open("rb") as source:
            length = int.from_bytes(source.read(8), "little")
            require(0 < length < 1024 ** 2, "header length")
            data = json.loads(source.read(length))
        data.pop("__metadata__", None)
        previous = 0
        for key, entry in sorted(data.items(), key=lambda x: x[1]["data_offsets"][0]):
            begin, end = entry["data_offsets"]
            require(key not in seen and weights[key] == part, "tensor assignment")
            require(entry["dtype"] == "BF16" and entry["shape"] == shapes[key], key)
            require(begin == previous and end - begin == 2 * math.prod(shapes[key]), key)
            previous = end
            seen.add(key)
        require(8 + length + previous == path.stat().st_size, "shard length")
        payload += previous
        disk += path.stat().st_size
    require(seen == set(shapes), "incomplete tensors")
    targets = [s for k, s in shapes.items() if k.endswith((".q_proj.weight", ".v_proj.weight"))]
    adapter = sum(sum(s) * 8 for s in targets)
    require(len(targets) == 72 and adapter == 2949120, "adapter size")
    index_bytes = index["metadata"]["total_size"]
    size = (directory / INDEX).stat().st_size
    return dict(revision=REVISION, files=len(pins), shards=len(shards), all_shapes=True,
                disk_bytes=disk, index_file_bytes=size, hub_artifact_size=disk + size,
                payload_bytes=payload, index_bytes=index_bytes,
                index_size_matches=index_bytes == payload,
                metadata_difference=index_bytes - payload, base_count=payload // 2,
                tensors=len(shapes), targets=len(targets), rank=8, adapter=adapter,
                adapter_fp32_bytes=adapter * 4)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    print(json.dumps(verify(parser.parse_args().directory), sort_keys=True))
