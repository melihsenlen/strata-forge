from terrain.noise import select
from terrain.mesh import normalize, heightmap_mesh, export
from terrain.config import load, mesh_path, cmap_rule


config = load()
mesh   = mesh_path(config)
cmap   = cmap_rule(config)

noise    = config["noise"]
terrain  = config["terrain"]


if __name__ == "__main__":
    hm, seed = select(noise, terrain)
    print(f"Noise: {noise['type'].upper()} | Seed: {seed}")

    # Generation
    hm = normalize(hm)
    vertices, faces = heightmap_mesh(hm, noise["height_scale"])

    # Exporting
    mesh.parent.mkdir(parents=True, exist_ok=True)
    export(vertices, faces, cmap, mesh)
    print(f"Exported: {mesh}")