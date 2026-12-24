import type { PlantInfo } from "../../types/plant";
import "./PlantResult.scss";

type PlantResultProps = {
  plant: PlantInfo;
};

function PlantResult({ plant }: PlantResultProps) {
  return (
    <section className="plant-result">
      <h2>{plant.common_name}</h2>
      <p>{plant.scientific_name}</p>
      <p>{plant.description}</p>

      <h3>Care Instructions</h3>
      <div className="plant-result__care-grid">
        <div className="plant-result__care-card">
          <h4>Watering</h4>
          <p>{plant.watering}</p>
        </div>
        <div className="plant-result__care-card">
          <h4>Sunlight</h4>
          <p>{plant.sunlight}</p>
        </div>
        <div className="plant-result__care-card">
          <h4>Soil</h4>
          <p>{plant.soil}</p>
        </div>
        <div className="plant-result__care-card">
          <h4>Temperature</h4>
          <p>{plant.temperature}</p>
        </div>
        <div className="plant-result__care-card">
          <h4>Humidity</h4>
          <p>{plant.humidity}</p>
        </div>
        <div className="plant-result__care-card">
          <h4>Difficulty</h4>
          <p>{plant.difficulty}</p>
        </div>
      </div>
    </section>
  );
}

export default PlantResult;
