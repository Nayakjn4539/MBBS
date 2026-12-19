---
status: pending
tags: []
subject: Microbiology
topic: Cestodes
up: 296
---

# Echinococcus Granulosus

### Classification and Morphology
Echinococcus granulosus, commonly known as the dog tapeworm, is a medically important cestode responsible for causing cystic hydatid disease in humans. 

**Morphological Forms:**
*   **Adult Worm:** Small tapeworm found in the intestine of dogs.
*   **Egg:** Morphologically similar to *Taenia* eggs. It consists of an oncosphere containing six hooklets, surrounded by an outer embryophore.
*   **Larva:** Known as the hydatid cyst. It is unilocular, subspherical, and its size typically ranges from a few millimeters to over 30 cm (usually 5–8 cm).

### Life Cycle and Transmission
The life cycle of Echinococcus granulosus requires two hosts to complete.

| Host Type | Animal | Role / Infection Stage |
| :--- | :--- | :--- |
| **Definitive host** | Dogs and other canines | Harbors the adult tapeworm in the intestines. |
| **Intermediate host** | Sheep and other herbivores | Harbors the hydatid cyst (larval stage) in tissue. |
| **Accidental host** | Humans | Acts as a dead-end host; harbors the hydatid cyst. |

*   **Mode of Transmission to Humans:** Humans acquire the infection via the ingestion of food or water contaminated with dog feces containing the infective eggs. Rarely, flies may serve as mechanical vectors.
*   **Development:** Ingested eggs hatch in the human or sheep intestine, penetrate the intestinal wall, and disseminate via the bloodstream to various organs (primarily liver and lungs) where they develop into a hydatid cyst.
*   **Transmission to Dogs:** Dogs acquire the infection by consuming the contaminated viscera of sheep that contain mature hydatid cysts. 

> [!warning] Diagram Alert
> Flowchart illustrating the life cycle of Echinococcus granulosus, highlighting the definitive host (dog), intermediate host (sheep), and the accidental dead-end host (human).

### Pathogenesis and Clinical Features
Most infections are initially asymptomatic and are discovered incidentally during imaging. The pathogenicity is strictly related to the space-occupying deposition of the hydatid cyst.

*   **Pressure Effects:** As the cyst slowly enlarges (growing up to 5–10 cm in the first year), it compresses surrounding tissues. In the liver (most common site), this presents as a palpable abdominal mass, [[Chronic Liver Disease|hepatomegaly]], abdominal tenderness, [[portal hypertension]], and [[ascites]].
*   **Obstruction:** Daughter cysts may erode into the biliary tree causing cholestasis, or into a bronchus causing dyspnea.
*   **Cyst Rupture:** This is a severe medical emergency. The leakage of highly antigenic cyst fluid can trigger a profound anaphylactic reaction or anaphylactic shock. 

### Laboratory Diagnosis
Diagnosis relies heavily on imaging, supported by serology and microscopy.

**1. Imaging Methods (Gold Standard for Detection)**
*   **[[Ultrasonography]] (USG):** The imaging method of choice due to high accuracy and low cost. It classically demonstrates the **Water lily sign** (which represents the detached inner membrane floating in the hydatid fluid) and the presence of daughter cysts.
*   **[[Computed Tomographyscan|Computed tomography]] (CT scan):** Highly sensitive (90–100%). It is superior for identifying smaller cysts, extra-hepatic lesions, and notably, calcified cysts (calcification occurs in about 10% of cysts over 5-10 years).
*   **[[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic resonance imaging]] (MRI):** Provides high contrast resolution to observe structural details of the cyst, though it is poor at detecting calcifications.

**2. Microscopy & Histopathology**
*   **Fluid Analysis:** Aspirated hydatid fluid is examined via direct wet mount or acid-fast staining to detect brood capsules and protoscolices. Grinding of these particles between glass slides is felt as **hydatid sand**.
*   **Histology:** Surgically removed cysts stained with H&E or Periodic acid Schiff (PAS) reveal three distinct layers: the outer pericyst, middle ectocyst, and inner endocyst with attached brood capsules.

**3. Immunodiagnosis & Skin Tests**
*   **Serology:** Antibody detection via ELISA, Indirect Hemagglutination (IHA), Latex Agglutination Test (LAT), and Western blot.
*   **Casoni test:** An intradermal skin test historically used for diagnosis (now largely replaced by serology and imaging).

### Treatment and Management
*   **Pharmacotherapy:** **[[Albendazole]]** is the medical drug of choice. 
*   **Minimally Invasive:** The **PAIR procedure** (**P**ercutaneous **A**spiration, **I**njection, **R**e-aspiration) is highly effective for uncomplicated cysts.
    *   *Mnemonic for PAIR:* **P**uncture → **A**spirate → **I**nject (scolicidal agent) → **R**e-aspirate.
*   **Surgery:** Surgical excision of intact cysts is performed if PAIR fails or is contraindicated. Extreme caution must be taken to avoid spillage of cyst contents to prevent [[anaphylaxis]] and secondary seeding.

### Prevention
*   Regular deworming of dogs with [[Praziquantel]].
*   Limiting the stray dog population.
*   Preventing dogs from consuming infected sheep viscera.
*   Vaccinating sheep.
*   Improving strict personal hygiene.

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
