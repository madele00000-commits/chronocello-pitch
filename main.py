import os

PITCH = "Suture: tie off a severed aorta during a magnitude 8 tremor, dropping your surgical clamp as fluorescent lights explode overhead."

def main():
    if len(PITCH) > 140:
        raise ValueError(f"Pitch exceeds 140 characters: {len(PITCH)}")
    
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="ascii", newline="") as f:
        f.write(PITCH)

if __name__ == "__main__":
    main()
