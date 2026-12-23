export type PlantInfo = {
  common_name: string;
  scientific_name: string;
  description: string;
  watering: string;
  sunlight: string;
  soil: string;
  temperature: string;
  humidity: string;
  difficulty: string;
};

export type AnalysisResponse = {
  status: "identified" | "unsupported_plant" | "uncertain" | "not_a_plant";
  plant: PlantInfo | null;
  message: string | null;
};
