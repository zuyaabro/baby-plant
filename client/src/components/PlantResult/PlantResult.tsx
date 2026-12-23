import type { PlantInfo } from "../../types/plant";

type PlantResultProps = {
  plant: PlantInfo;
};

function PlantResult({ plant }: PlantResultProps) {
  return (
    <section>
      <h2>{plant.common_name}</h2>
      <p>{plant.scientific_name}</p>
      <p>{plant.description}</p>
    </section>
  );
}

export default PlantResult;
