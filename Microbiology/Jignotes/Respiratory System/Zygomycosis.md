---
status: pending
tags: []
subject: Microbiology
topic: Respiratory System
up: 568
---

# Zygomycosis

### Etiology and Microbiology of Zygomycosis
Zygomycosis, commonly referred to clinically as [[Mucormycosis]], is an aggressive, opportunistic, and often fatal invasive fungal infection. It is caused by ubiquitous, saprophytic fungi belonging to the order Mucorales. These fungi are angioinvasive, meaning they readily invade blood vessels, leading to thrombosis and tissue necrosis.

**Common Causative Agents:**
*   *Rhizopus oryzae* (also known as *Rhizopus arrhizus*) – Most common cause worldwide.
*   *Mucor* species
*   *Absidia corymbifera*
*   *Rhizomucor pusillus*

**Morphological Characteristics:**
*   **Hyphae:** Characterized by broad, ribbon-like, aseptate hyphae (or sparsely septate) exhibiting wide, obtuse angle branching or right-angle branching.
*   **Reproduction:** Asexual reproduction occurs via sporangiospores contained within a sac-like structure called a sporangium, which is supported by a sporangiophore.

> [!warning] Diagram Alert
> microscopic appearance of broad aseptate hyphae with obtuse right-angle branching and a sporangium containing sporangiospores

### Risk Factors and Predisposing Conditions
Fungi causing Zygomycosis are ubiquitous in soil and decaying organic matter (like old bread and rotting fruit). They rarely infect healthy individuals but thrive when host immunity or metabolic states are compromised. 

**Mnemonic for Mucormycosis Risk Factors:** **D-I-A-B-E-T-E-S**
*   **D** – [[Diabetic ketoacidosis]] (DKA): The most significant risk factor. Acidosis causes the release of free iron from sequestered binding proteins (transferrin), which acts as a powerful growth stimulant for the fungus.
*   **I** – [[Immunosuppression]] (e.g., severe [[neutropenia]], prolonged corticosteroid therapy, post-COVID-19 status).
*   **A** – Acidotic states (other than DKA, such as end-stage renal disease).
*   **B** – [[Burns]] and severe skin trauma.
*   **E** – [[Clinical Manifestations of Renal Disease|End-stage renal disease]].
*   **T** – Transplant recipients (solid organ or bone marrow).
*   **E** – Excess Iron / Deferoxamine therapy (an iron chelator that *Rhizopus* utilizes as a siderophore to acquire iron).
*   **S** – Systemic malignancies (e.g., [[leukemia]], [[lymphoma]]).

### Clinical Manifestations
Due to its angioinvasive nature, Mucormycosis causes rapid infarction and necrosis of host tissues. It presents in several distinct clinical forms:

#### 1. Rhinocerebral Mucormycosis
*   **Target Population:** Most common form; classically seen in patients with Diabetic ketoacidosis.
*   **Pathogenesis:** Inhaled spores colonize the nasal mucosa and [[paranasal sinuses]], progressing rapidly to the orbits, palate, and brain.
*   **Signs & Symptoms:** Severe facial pain, headache, [[proptosis]] (bulging of the eye), [[orbital cellulitis]], and vision loss.
*   **Hallmark Sign:** Formation of a black, necrotic eschar on the nasal septum or hard palate.

#### 2. Pulmonary Mucormycosis
*   **Target Population:** Second most common form; predominantly seen in patients with leukemia or profound neutropenia.
*   **Signs & Symptoms:** Fever, progressive dyspnea, cough, and hemoptysis. Often mimics invasive [[Aspergillosis]].
*   **Radiography:** Shows patchy infiltrates, consolidation, or cavities. 

#### 3. Other Forms
*   **Cutaneous Mucormycosis:** Direct inoculation of spores into damaged skin (e.g., burn patients). 
*   **Gastrointestinal Mucormycosis:** Rare, but can manifest as [[necrotizing enterocolitis]] in premature neonates.
*   **Disseminated Mucormycosis:** Hematogenous spread to the brain and other organs; carries a very poor prognosis.

### Laboratory Diagnosis
Because Zygomycosis can be fatal within days, rapid diagnosis is critical. 

*   **Specimen Collection:** Sputum, bronchoalveolar lavage (BAL), tissue biopsy, or necrotic debris aspirates.
*   **Direct Microscopy:** [[KOH mount]] or histopathological stains (such as Hematoxylin and Eosin stain or Gomori methenamine silver stain) reveal the characteristic thick, broad, aseptate hyphae with right-angle branching.
*   **Fungal Biomarkers:** Unlike many other invasive fungal infections, tests for Beta-D-glucan and Galactomannan are **negative** in Mucormycosis.

#### Fungal Culture
Specimens are inoculated onto Sabouraud Dextrose Agar (SDA) and incubated at 25°C.
*   **Macroscopic Appearance:** Rapidly growing, fluffy, white cottony-woolly colonies that quickly fill the culture tube or petri dish (often referred to as "lid lifters"). With sporulation, they develop a brownish-black "salt and pepper" appearance.
*   **Microscopic Differentiation of Genera:** Genera are differentiated via a Lactophenol cotton blue mount based on the presence and location of root-like structures called rhizoids.

| Fungal Genus | Presence & Location of Rhizoids |
| :--- | :--- |
| *Rhizopus* | Present; Nodal (directly opposite the sporangiophore) |
| *Absidia* | Present; Internodal (between the sporangiophores) |
| *Mucor* | Absent (No rhizoids present) |

### Management and Treatment
Treating Zygomycosis requires a highly aggressive, multi-modal approach. Delaying treatment significantly increases mortality.

1.  **Antifungal Pharmacotherapy:**
    *   **Drug of Choice:** High-dose [[Amphotericin|Liposomal Amphotericin B]].
    *   **Alternative/Step-down therapy:** [[Posaconazole]] or [[Isavuconazole]] (useful for extended maintenance therapy after initial stabilization).
    *   *Note:* Fungi causing Zygomycosis lack target susceptibility to common azoles like fluconazole and to echinocandins (which target beta-D-glucan).
2.  **Surgical Intervention:** 
    *   Extensive and repeated surgical debridement of necrotic, infected tissue is absolutely essential, as the thrombosed, avascular tissue prevents intravenous antifungal drugs from reaching the infection site.
3.  **Reversal of Underlying Conditions:**
    *   Rapid correction of [[hypoxia]], [[acidosis]], and hyperglycemia in Diabetic ketoacidosis.
    *   Tapering or discontinuation of immunosuppressive drugs and [[Topical and Systemic Corticosteroids|corticosteroids]] if possible.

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
