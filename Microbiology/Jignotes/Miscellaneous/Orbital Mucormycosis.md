---
status: pending
tags: []
subject: Microbiology
topic: Miscellaneous
up: 621
---

# Orbital Mucormycosis

### Overview of Orbital Mucormycosis
Orbital Mucormycosis (often presenting as part of the broader Rhinocerebral mucormycosis spectrum) is a rapidly progressive, opportunistic, and frequently fatal fungal infection. It primarily involves the nasal passages and paranasal sinuses, aggressively extending to the orbits, palate, and brain.

### Etiological Agents
The disease is caused by environmental saprophytic fungi belonging to the class **Zygomycetes** (Order: Mucorales). The most common isolates include:
*   *Rhizopus oryzae* (most common)
*   *Mucor species*
*   *Absidia corymbifera*
*   *Rhizomucor pusillus*

### Risk Factors and Predisposing Conditions
These fungi are ubiquitous in nature but typically only infect debilitated or immunocompromised hosts.
*   **[[Diabetic ketoacidosis]] (DKA):** This is the *most important risk factor*. Acidosis causes the dissociation of free iron from sequestered binding proteins in the serum, creating an iron-rich environment that promotes rapid fungal proliferation.
*   **Iron therapy and Deferoxamine:** Deferoxamine acts as a siderophore for the fungus, enhancing its iron uptake.
*   **[[Neutropenia]] and Corticosteroid Therapy:** Leads to profound defects in macrophage and neutrophil phagocytic functions.
*   **[[Clinical Manifestations of Renal Disease|End-stage renal disease]]**
*   **Post-COVID-19 status**

*Mnemonic for Risk Factors:* **D-I-N-E**
*   **D**iabetic ketoacidosis
*   **I**ron overload / Immunosuppression
*   **N**eutropenia
*   **E**nd-stage renal disease

### Pathogenesis
*   **Inhalation:** Fungal spores are inhaled from the environment and deposit in the nasal mucosa or [[paranasal sinuses]].
*   **Tissue Invasion:** In susceptible hosts, the spores germinate into invasive hyphae.
*   **Angioinvasion:** The major hallmark of mucormycosis is its propensity to invade blood vessels. This leads to endothelial damage, [[thrombosis]], and subsequent ischemic necrosis of the surrounding soft tissues and bone.
*   **Contiguous Extension:** The infection spreads directly from the sinuses to the orbit, hard palate, and eventually into the [[central nervous system]].

### Clinical Manifestations
The clinical presentation is extremely aggressive. Because it is fast-moving, many cases are unfortunately diagnosed late.
*   **Initial Symptoms:** Acute eye and facial pain, headache, nasal congestion, and fever.
*   **Orbital Signs:** Rapid progression causes [[orbital cellulitis]], [[proptosis]] (bulging of the eye), ophthalmoplegia, and profound vision loss.
*   **Necrotic Lesions:** Tissue ischemia leads to the development of a characteristic **black eschar** (necrotic tissue) frequently visualized on the hard palate, nasal mucosa, or facial skin.
*   **Cerebral Extension:** Extension to the brain leads to altered mental status, coma, and ultimately death.

> [!warning] Diagram Alert
> face of a patient demonstrating unilateral proptosis, periorbital edema, and a classic black eschar on the hard palate and nasal bridge

### Laboratory Diagnosis

**1. Specimen Collection**
*   Scrapings from the nasal mucosa.
*   Tissue biopsies from the necrotic edge of the lesion.

**2. Direct Microscopy**
*   **[[KOH mount]] (10-20%):** Dissolves host cellular debris to clearly reveal the fungal elements.
*   **Histopathological Staining:** Features pathognomonic fungal morphology:
    *   **Broad, ribbon-like hyphae** (10–20 μm wide).
    *   **Aseptate hyphae** (lacking cross-walls, or pauci-septate).
    *   **Wide-angle branching** (branching at obtuse or right angles, approximately 90°).

> [!warning] Diagram Alert
> microscopic comparison showing the broad, aseptate, 90-degree branching hyphae of mucormycosis versus the narrow, septate, 45-degree acute branching hyphae of aspergillus

**3. Fungal Culture**
*   Grown on **Sabouraud Dextrose Agar (SDA)** at 25°C.
*   **Macroscopic appearance:** Yields rapid, fluffy, white, cottony-wooly colonies that quickly fill the culture tube (often referred to clinically as **"lid lifters"**). As they mature, they take on a brownish-black ("salt and pepper") appearance due to heavy sporulation.

**4. Microscopic Species Identification (LPCB Mount)**
*   Stained using **Lactophenol Cotton Blue** (LPCB) to visualize asexual sporulating structures (sporangia, sporangiophores). Genera are differentiated by the presence and relative location of root-like structures called **rhizoids**.

| **Fungal Species** | **Presence and Location of Rhizoids** |
| :--- | :--- |
| *Rhizopus* | Nodal rhizoids (located directly below the sporangiophore) |
| *Absidia* | Internodal rhizoids (located on the hyphae between sporangiophores) |
| *[[Mucormycosis\|Mucor]]* | No rhizoids present |

**5. Radiological Imaging**
*   **MRI Brain and Orbit:** The imaging modality of choice to accurately assess the extent of soft tissue involvement, [[Cavernous Sinus Thrombosis]], and intracranial extension.

### Management
Because the disease is rapidly fatal, treatment must be considered a medical emergency and utilizes a multimodal approach.

**1. Medical Therapy**
*   **Drug of Choice:** High-dose intravenous **[[Amphotericin|Liposomal Amphotericin B]]**.
*   **Alternative/Step-down Therapy:** **[[Posaconazole]]** or **[[Isavuconazole]]** are used as step-down therapy after initial stabilization, or for salvage therapy. 

**2. Surgical Intervention**
*   Aggressive and early **surgical debridement** of all necrotic tissue is mandatory. Because the fungus causes severe vascular thrombosis, systemic antifungal drugs cannot successfully penetrate the dead, avascular tissue.

**3. Systemic Management**
*   Immediate correction of the underlying predisposing condition (e.g., rigorous glycemic control and correction of acidosis in Diabetic ketoacidosis, cessation of deferoxamine, or rapid tapering of immunosuppressants).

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
