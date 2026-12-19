---
status: pending
tags: []
subject: Microbiology
topic: Respiratory System
up: 569
---


# Pulmonary Aspergillosis

### Etiology
Aspergillosis is an opportunistic mycosis caused by species of the genus [[Aspergillus]], which are ubiquitous filamentous molds found in dust, soil, and decomposing organic matter. Infection is typically acquired through the inhalation of airborne conidiospores.

The most clinically significant species include:
*   **[[Aspergillus fumigatus]]**: Most common cause of acute pulmonary and allergic aspergillosis.
*   **[[Aspergillus flavus]]**: More frequently associated with sinus, skin, and ocular infections, as well as hospital outbreaks. Produces aflatoxin (a mycotoxin linked to [[hepatocellular carcinoma]]).
*   **[[Aspergillus niger]]**: Commonly colonizes the respiratory tract and is a frequent cause of [[otitis externa]].

### Risk Factors
Host immunity plays a critical role in the clinical presentation. Key predisposing factors include:
1.  **Glucocorticoid use** (Most important risk factor)
2.  **Profound neutropenia** or neutrophil dysfunction
3.  **Underlying lung disease** (e.g., [[tuberculosis]], chronic obstructive pulmonary disease, [[sarcoidosis]], [[cystic fibrosis]])
4.  **[[Immunosuppression]]** (e.g., [[leukemia]], [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]], [[organ transplantation]], anti-tumor necrosis factor therapy)
5.  **Broad-spectrum antibiotics**

> **Mnemonic for Risk Factors: CAN'T**
> **C**orticosteroids (Glucocorticoids)
> **A**ntibiotics (Broad-spectrum) / **A**nti-TNF therapy
> **N**eutropenia
> **T**issue damage in lungs (TB cavities, COPD)

---

### Clinical Manifestations
The incubation period varies from 2 to 90 days. The clinical spectrum of [[Aspergillosis#Pulmonary Aspergillosis|pulmonary aspergillosis]] depends primarily on the patient's immune status.

#### 1. Allergic Aspergillosis
*   **Allergic bronchopulmonary aspergillosis (ABPA):** A hypersensitivity reaction to *Aspergillus* colonization in the airways, typically seen in patients with [[asthma]] or cystic fibrosis.
*   **Severe bronchial asthma**
*   **Extrinsic allergic alveolitis**

#### 2. Non-Invasive Colonization
*   **[[Aspergillosis|Aspergilloma]] (Fungal Ball):** A mass of hyphal tissue that forms inside pre-existing lung cavities (e.g., cavities left by healed [[Tuberculosis#Pulmonary Tuberculosis|pulmonary tuberculosis]]). It is typically non-invasive but can cause severe [[Common Respiratory symptoms#Hemoptysis|hemoptysis]].

#### 3. Invasive Aspergillosis
*   **Acute angio-invasive pulmonary aspergillosis:** The most severe and often fatal form. The fungi invade the pulmonary vasculature, causing [[thrombosis]], hemorrhagic infarction, and [[Tissue Necrosis|necrosis]]. It can rapidly disseminate hematogenously to the brain (causing [[brain abscess]]), [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], and other organs.
*   **Chronic cavitary pulmonary aspergillosis**

---

### Laboratory Diagnosis

#### Specimen Collection
Depending on the presentation, specimens may include sputum, bronchoalveolar lavage (BAL) fluid, bronchial washings, or tissue biopsies.

#### Direct Microscopy and Histopathology
*   **Techniques:** 10% [[KOH mount]], Periodic acid-Schiff stain (PAS), Gomori methenamine silver stain (GMS), or Hematoxylin and Eosin stain (H&E).
*   **Microscopic Hallmark:** Reveals narrow, **septate hyphae** with **acute angle branching** (45-degree, V-shaped, dichotomous branching).
*   *Note:* This differentiates it from agents of [[mucormycosis]] (like Mucor and Rhizopus), which have broad, aseptate hyphae with right-angle branching.

> [!warning] Diagram Alert
> Microscopic morphology of Aspergillus showing narrow, septate hyphae with characteristic 45-degree acute-angle branching

#### Culture
*   Grows readily on Sabouraud dextrose agar (SDA) at 25°C.
*   Identification relies on both macroscopic colony appearance and microscopic morphology (via Lactophenol cotton blue mount).

| Species | Macroscopic Appearance (Colonies on SDA) | Microscopic Appearance (Vesicle and Phialides) |
| :--- | :--- | :--- |
| **Aspergillus fumigatus** | Smoky, blue-green colonies | Phialides cover the upper 2/3 of the vesicle |
| **Aspergillus flavus** | Yellow-green colonies | Phialides cover the entire surface of the vesicle |
| **Aspergillus niger** | Black colonies (salt and pepper appearance) | Phialides completely cover the large vesicle |

#### Antigen Detection
*   **Galactomannan antigen test:** An [[enzyme-linked immunosorbent assay]] (ELISA) detecting specific cell-wall antigens in serum or BAL fluid. Highly useful for early diagnosis of invasive disease.
*   **Beta-D-Glucan assay:** A non-specific fungal marker that is positive in aspergillosis (as well as candidiasis and pneumocystosis).

---

### Treatment
Management strategies are dictated by the clinical form of the disease:

1.  **Invasive Aspergillosis:** 
    *   Drug of choice: **[[Voriconazole]]**.
    *   Alternatives: **[[Amphotericin|Liposomal amphotericin B]]**, **[[Posaconazole]]**, or Echinocandins (e.g., **[[Caspofungin]]**, **[[Micafungin]]**).
2.  **Aspergilloma:**
    *   Medical therapy is often ineffective because drugs cannot penetrate the avascular fungal mass.
    *   **Surgical excision** of the infected tissue/cavity is the definitive treatment if the patient is symptomatic (e.g., massive bleeding).
3.  **Allergic Bronchopulmonary Aspergillosis:**
    *   Managed primarily with **Systemic corticosteroids** to reduce inflammation.
    *   Antifungals (like [[Itraconazole]]) may be added to decrease the fungal burden and reduce the required steroid dose.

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
