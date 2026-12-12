from dataclasses import dataclass

GIB = 1024 ** 3

@dataclass(frozen=True)
class Config:
    parameters: int
    weight_bits: int
    layers: int
    kv_heads: int
    head_dim: int
    context: int
    slots: int
    cache_bytes: int = 2

def memory(config):
    weight = config.parameters * config.weight_bits / 8
    # One key and one value per layer, token and concurrent slot.
    kv = (2 * config.layers * config.kv_heads * config.head_dim
          * config.context * config.slots * config.cache_bytes)
    return weight / GIB, kv / GIB

if __name__ == "__main__":
    for bits, context, slots in [(16, 4096, 1), (4, 4096, 1), (4, 8192, 2)]:
        config = Config(7_000_000_000, bits, 32, 8, 128, context, slots)
        weight, cache = memory(config)
        print(bits, context, slots,
              f"权重≈{weight:.2f} GiB, KV≈{cache:.2f} GiB, 小计≈{weight+cache:.2f} GiB")
