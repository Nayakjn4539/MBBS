---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 166
---

# Discuss the vector control methods of malaria. Add

### Vector Control Methods of Malaria

Vector control is the primary weapon to control and interrupt malaria transmission in endemic areas. Modern malaria control relies on **Integrated Vector Management (IVM)**, which entails the use of a range of biological, chemical, and physical interventions in combination to ensure cost-effectiveness and reduce reliance on any single intervention.

> [!warning] Diagram Alert
> Flowchart depicting the classification of Malaria Vector Control Methods: 1. Anti-Adult Measures, 2. Anti-Larval Measures, 3. Personal Prophylaxis, 4. Genetic Control

#### 1. Anti-Adult Measures
These measures aim to decrease the lifespan and density of adult mosquitoes, preventing them from living long enough to transmit the *Plasmodium* parasite.

*   **Indoor Residual Spraying (IRS):** Application of insecticides to the inner surfaces of human dwellings and cattle sheds where endophilic (indoor-resting) mosquitoes rest after a blood meal. 
    *   **DDT** is the insecticide of choice (if the vector is sensitive). It acts as a contact nerve poison and its residual action lasts for 6 to 12 months.
    *   If resistance to DDT is noted, **Malathion** or **Synthetic Pyrethroids** (e.g., Deltamethrin) are used as alternatives.

| Insecticide | Dosage | Average Duration of Effectiveness |
| :--- | :--- | :--- |
| **DDT** | 1 to 2 g/m² | 6 to 12 months |
| **Malathion** | 2 g/m² | 3 months |
| **Lindane (HCH)** | 0.5 g/m² | 3 months |
| **OMS-33 (Propoxur)** | 2 g/m² | 3 months |
*(Source data for table)*

*   **Space Sprays:** Destruction of flying mosquitoes by contact with insecticides in the air.
    *   **Pyrethrum extract:** A nerve poison that kills insects instantly on contact (knock-down effect) but has no residual action.
    *   **Ultra-Low Volume (ULV) fogging:** Uses Malathion or Fenitrothion, highly effective during epidemics.

#### 2. Anti-Larval Measures
*   **Environmental Control (Source Reduction):** The most effective and permanent approach. It includes minor engineering methods like filling, leveling, and drainage of breeding places, as well as intermittent irrigation.
*   **Chemical Control:**
    *   *Mineral Oils:* Diesel oil, kerosene, or malariol (40-90 L/hectare). Forms a thin film cutting off oxygen supply to larvae and pupae.
    *   *Paris Green (Copper acetoarsenite):* Applied as 2% dust (1 kg/hectare). Acts as a **stomach poison** specifically killing surface-feeding *Anopheles* larvae.
    *   *Synthetic Insecticides:* Abate (Temephos) at 1 ppm, Fenthion, and Chlorpyrifos.
*   **Biological Control:**
    *   *Larvivorous fishes:* *Gambusia affinis* (surface feeder) and *Poecilia reticulata* (guppy) introduced in water bodies.
    *   *Biocides:* *Bacillus thuringiensis israelensis* (Bti) and *Bacillus sphaericus* produce toxins highly lethal to mosquito larvae.

#### 3. Personal Protection Measures
*   **Insecticide-Treated Bed Nets (ITBNs) / Long-Lasting Insecticidal Nets (LLINs):** Nets treated with synthetic pyrethroids (e.g., Deltamethrin 2.5%, Cyfluthrin) which repel and kill mosquitoes. 
    *   Standard requirements: >150 holes per square inch, hole diameter <0.0475 inch.
*   **Repellents:** Application of Diethyltoluamide (DEET), ethyl hexanediol, or neem oil on exposed skin.
*   **Screening:** Proofing houses, doors, and windows with wire gauze (16 meshes to the inch).

#### 4. Genetic Control
*   Release of males sterilized by gamma irradiation or chemosterilants into the wild. 
*   Other methods in the research phase include cytoplasmic incompatibility and chromosomal translocations.

---

### Limitations of Vector Control Methods

Despite spectacular historical successes, pure reliance on vector control faces major hurdles leading to malaria resurgence.

*   **Insecticide Resistance:** Widespread, prolonged, and indiscriminate use of agricultural and public health pesticides has caused mosquitoes to develop biochemical and genetic resistance (e.g., to DDT and Malathion).
*   **Public Non-Compliance:** Acceptance of IRS has drastically fallen. People refuse spraying due to the white marks left on plastered walls, the acrid smell of Malathion, or they simply replaster their walls immediately after spraying, rendering the insecticide useless.
*   **Vector Behavior (Exophily):** Many forest and hilly vector species (e.g., *Anopheles dirus*) bite humans indoors but immediately rest outdoors (exophily) or in the forest, completely avoiding the residual insecticides sprayed on indoor walls.
*   **Environmental Pollution:** Persistent organochlorines like DDT cause ecological damage and bioaccumulation, restricting their use globally.
*   **High Financial Cost:** When vectors become resistant to cheap drugs like DDT, switching to alternative organophosphates or carbamates imposes a substantial financial burden on developing nations.
*   **Man-Made Malaria:** Unplanned urbanization, construction projects, and irrigation canals continuously create new, abundant breeding sites faster than anti-larval measures can eliminate them.

> **Mnemonic to remember Limitations:** **PRICE**
> **P**ublic refusal (smells, wall stains)
> **R**esistance (genetic & biochemical)
> **I**nsect behavior (exophily/outdoor resting)
> **C**ost (newer insecticides are expensive)
> **E**nvironmental toxicity

*Clinical Relevance:* 
Vector control remains the backbone of malaria prevention. Because natural human immunity to *Plasmodium* wanes quickly and no 100% effective universal vaccine currently exists for all ages and species, limiting the human-vector contact rate is the absolute most clinically significant step to prevent severe falciparum malaria complications (like cerebral malaria and blackwater fever) in susceptible pediatric and pregnant populations.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
