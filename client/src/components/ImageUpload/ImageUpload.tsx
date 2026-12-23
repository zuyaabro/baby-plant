import "./ImageUpload.scss";

function ImageUpload() {
  return (
    <section className="hero">
      <h2>Upload Your Plant Image</h2>
      <label htmlFor="plant-image">Choose a plant photo</label>
      <input id="plant-image" type="file" />
      <button type="button">Analyze Plant</button>
    </section>
  );
}

export default ImageUpload;
