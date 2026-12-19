---
status: pending
tags: []
subject: Microbiology
topic: Parasitic
up: 278
---

# Balamuthia Mandrillaris

Balamuthia mandrillaris is a free-living, heterotrophic amoeba that acts as an opportunistic pathogen in humans. It is primarily known for causing Granulomatous amoebic encephalitis (GAE) and characteristic skin lesions. 

#### History and Epidemiology
*   **Discovery**: First discovered in a pregnant mandrill (an Old World monkey) at the San Diego Zoo, which is how it acquired its species name. 
*   **Distribution**: Found mainly in the temperate regions of the world. The majority of reported cases are from the United States and South America.
*   **Habitat**: Ubiquitous in soil and water.

#### Morphology
Balamuthia mandrillaris exists in two morphological stages. Unlike *Naegleria*, it **does not** have a flagellated form.

1.  **Trophozoite Stage**:
    *   **Size**: Approximately 30 µm in diameter.
    *   **Shape**: Irregular shape characterized by finger-like or branching pseudopodia.
    *   **Nucleus**: Contains an abnormally large, vesicular [[nucleus]].
2.  **Cyst Stage**:
    *   **Size**: Measures 6–30 µm in diameter.
    *   **Structure**: Uniquely surrounded by a **three-layered cell wall**:
        *   Outer wrinkled ectocyst
        *   Middle mesocyst
        *   Inner thin endocyst
    *   Can be found in both tissues and [[cerebrospinal fluid]] (CSF).

> [!warning] Diagram Alert
> morphological forms of balamuthia mandrillaris showing trophozoite with branching finger like pseudopodia and the cyst stage depicting the distinct three layered cell wall

#### Pathogenesis and Clinical Features
*   **Portal of Entry**: The amoeba typically enters the human body through the respiratory tract (via inhalation of cysts/trophozoites) or through open [[skin wounds]].
*   **Spread**: Follows a hematogenous spread (via the bloodstream) to reach the [[central nervous system]] (CNS).
*   **Clinical Syndromes**:
    *   **Granulomatous amoebic encephalitis (GAE)**: A subacute to chronic, progressive infection of the CNS. It presents as a space-occupying lesion in the brain.
    *   **[[Vitamin A#Cutaneous Lesions|Cutaneous lesions]]**: Often presents as painless nodules or skin ulcers, which can sometimes precede the neurological symptoms by months.

#### Laboratory Diagnosis
Diagnosis is often challenging and relies on a combination of microscopy, imaging, and advanced molecular techniques.

*   **[[Haemophilus Influenzae Meningitis#Cerebrospinal Fluid Analysis|Cerebrospinal fluid analysis]] (CSF)**: Shows lymphocytosis (lymphocytic pleocytosis), which helps differentiate it from the neutrophilic response seen in primary amoebic meningoencephalitis.
*   **Microscopy**: Both trophozoites and cysts can be visualized in brain biopsies, skin biopsies, or CSF using stains like Hematoxylin and Eosin (H&E).
*   **Culture**: 
    *   Unlike *Acanthamoeba*, it may grow *without* a bacterial supplement.
    *   Its growth is **not affected by sodium chloride** (NaCl) concentration.
*   **Radiology/Imaging**: [[Computed Tomographyscan|Computed tomography]] (CT) scans or [[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic resonance imaging]] (MRI) typically show single or multiple space-occupying lesions in the brain. 

#### Comparison: Acanthamoeba vs. Balamuthia mandrillaris
While both cause GAE, they possess distinct microbiological and diagnostic differences.

| Feature | [[Acanthamoeba]] species | Balamuthia mandrillaris |
| :--- | :--- | :--- |
| **Pseudopodia Type** | Thorn-like (acanthopodia) | Finger-like / Branching |
| **Cyst Wall** | Double-walled (wrinkled ectocyst) | Three-layered (ectocyst, mesocyst, endocyst) |
| **Culture Requirements** | Requires bacterial supplement | May grow without bacterial supplement |
| **NaCl Sensitivity** | Does not grow with > 0.4% NaCl | Not affected by NaCl concentration |

#### Fun Mnemonic to Remember *Balamuthia*!
**BALAMUTHIA**:
*   **B**rain infection (Granulomatous amoebic encephalitis)
*   **A**moeba (Free-living)
*   **L**ayers (**Three** layers in the cyst wall)
*   **A**nimal origin (Discovered in a pregnant Mandrill)
*   **M**ononuclear response (Lymphocytosis in CSF)
*   **U**lcers on the skin
*   **T**hree-layered cyst (Ecto, Meso, Endo)
*   **H**ematogenous spread to the CNS
*   **I**nhalation or injury (Routes of entry)
*   **A**bsent flagellated stage (Only cysts and trophozoites)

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
