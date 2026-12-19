---
status: pending
tags: []
subject: Microbiology
topic: Mycology
up: 253
---
# Aspergillus Flavus

**General Characteristics**
*   **Aspergillus flavus** is a ubiquitous, saprophytic, opportunistic mold (fungus) found in soil, dust, and decaying organic matter.
*   It belongs to the class **Ascomycetes** and is a common laboratory contaminant as well as a significant opportunistic human pathogen.
*   Characterized morphologically by the presence of narrow, **septate hyphae** exhibiting **acute angle branching** (approximately 45 degrees).

---

### Pathogenesis and Clinical Manifestations

While **[[Aspergillus fumigatus]]** is the most common cause of invasive pulmonary disease, **Aspergillus flavus** holds specific clinical significance in particular sites and toxin production. 

**1. Localized and Invasive Infections**
*   **[[Nosocomial infections]]**: It is a frequent cause of hospital-acquired outbreaks, often linked to construction dust.
*   **Sinusitis**: Frequently causes both invasive and allergic fungal sinusitis.
*   **Cutaneous infections**: Primary **cutaneous aspergillosis** can occur, especially at the site of intravenous catheters in neutropenic patients or in burn patients. 
*   **Ocular infections**: A leading cause of fungal **[[keratitis]]** and **endophthalmitis**. 

**2. Allergic Manifestations**
*   Can trigger **Allergic bronchopulmonary aspergillosis** (ABPA) and severe [[bronchial asthma]] in sensitized hosts.

**3. Mycotoxicosis (Toxin Ingestion)**
*   **Aspergillus flavus** (along with *A. parasiticus* and *A. nomius*) is notorious for producing **[[Hepatocellular carcinoma|Aflatoxin]]**, a highly toxic and carcinogenic mycotoxin.
*   **Sources of Aflatoxin**: Contaminated nuts, groundnuts, maize, and corn.
*   **Clinical Conditions caused by Aflatoxin**:
    *   **Hepatoma** (Hepatocellular carcinoma)
    *   **Hepatitis**
    *   **Indian childhood cirrhosis**
    *   **Reye's syndrome**

---

### Laboratory Diagnosis

**1. Specimen Collection**
*   Depending on the site of infection: Sputum, bronchoalveolar lavage (BAL), tissue biopsies, corneal scrapings, or pus.

**2. Direct Microscopy**
*   **[[KOH Mount|Potassium hydroxide]] (KOH) mount** or **Calcofluor white stain**: Reveals narrow (2–4 μm), hyaline, **septate hyphae** with **acute angle dichotomous branching**.
*   **Histopathology**: Periodic acid-Schiff (PAS) or Gomori methenamine silver (GMS) stains of tissue sections demonstrate the characteristic tissue-invasive hyphae.

**3. Fungal Culture**
*   Grows rapidly (within 3 to 4 days) at 25°C on standard fungal media like **Sabouraud Dextrose Agar** (SDA) without cycloheximide (since cycloheximide inhibits *Aspergillus*).

| Feature | Description |
| :--- | :--- |
| **Macroscopic (Colony) Appearance** | Granular to powdery colonies with a distinctive **yellow-green** or **yellowish-brown** surface pigment. |
| **Microscopic Appearance (LPCB Mount)** | The **conidiophore** arises from the hyphae, ending in a swollen **vesicle**. The **phialides** (sterigmata) cover the **3/4th of the vesicle** (radiating outwards), bearing long chains of round **conidia**. |

> [!warning] Diagram Alert
> microscopic morphology of aspergillus flavus showing septate hyphae conidiophore vesicle phialides covering three fourths of the vesicle and chains of conidia

**4. Serological and Biomarker Tests**
*   **Galactomannan antigen test**: Detected in serum or BAL fluid via ELISA; an excellent marker for early diagnosis of invasive aspergillosis.
*   **Beta-D-Glucan (BDG) assay**: A non-specific marker for invasive fungal infections, prominently positive in Aspergillus infections.
*   **Antibody detection**: Useful specifically in the diagnosis of Allergic bronchopulmonary aspergillosis (ABPA) and aspergilloma.

---

### Differential Diagnosis of Medically Important Aspergilli

| Fungus | Macroscopic Colony Color | Vesicle Coverage by Phialides |
| :--- | :--- | :--- |
| **Aspergillus fumigatus** | Blue-green / Smoky green | Upper 1/2 of the vesicle |
| **Aspergillus flavus** | Yellow-green / Yellow-brown | 3/4th of the vesicle |
| **[[Aspergillus niger]]** | Black (Salt and pepper appearance) | Complete vesicle (Entire surface) |

---

### Treatment

*   **Drug of Choice**: **[[Voriconazole]]** is the gold standard for invasive aspergillosis.
*   **Alternative Therapies**: **[[Amphotericin|Liposomal amphotericin B]]** or **[[Posaconazole]]**.
*   **Salvage Therapy**: **[[Caspofungin]]** (or other [[Echinocandins]]), which inhibit beta-glucan synthesis in the fungal cell wall.
*   **Surgical Intervention**: Excision is often required for an **[[Aspergillosis|aspergilloma]]** (fungus ball) or extensive necrotic tissue in invasive disease. 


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
