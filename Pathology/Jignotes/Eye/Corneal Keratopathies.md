---
status: pending
tags: []
subject: Pathology
topic: Eye
up: 1086
---

# Corneal Keratopathies

### Corneal Pathologies and Systemic Manifestations 

> [!warning] Diagram Alert
> Cross-sectional drawing of the globe of the eye, specifically highlighting the outermost cornea-sclera layer and the internal layers like Descemet's membrane

#### 1. Normal Anatomical Context
The globe of the eye is structurally composed of three distinct layers. The outermost protective layer is the **cornea-sclera**, followed by the intermediate choroid-iris layer, and the innermost [[retina]]. Pathologic alterations to the [[cornea]] often arise secondary to systemic infections, metabolic defects, and autoimmune disorders. 

#### 2. Infectious Conditions
*   **[[Congenital Syphilis]]**: Characterized by the late manifestation of **[[interstitial keratitis]]**.
    *   It presents as part of a distinctive clinical triad.
    *   *Mnemonic for [[Keratitis#Hutchinson's Triad|Hutchinson's triad]]:* **HIT**
        *   **H**earing loss (Eighth-nerve deafness)
        *   **I**nterstitial keratitis
        *   **T**eeth abnormalities (Hutchinson's teeth, presenting as small, peg-shaped, or screwdriver-shaped incisors)

#### 3. Metabolic and Genetic Disorders
*   **[[Wilson's disease]]**: Involves toxic cellular injury due to defective copper metabolism. In the eye, it classically manifests as greenish-brown deposits of [[copper]] strictly localized within **Descemet's membrane** of the cornea.
*   **[[Mucopolysaccharidoses]] (MPS)**:
    *   **[[Lysosomal storage disorders|Hurler syndrome]]** (MPS I): A severe lysosomal storage disease characterized by the presence of dense **corneal clouding**.
    *   **Hunter syndrome** (MPS II): An X-linked recessive disorder that presents with a milder clinical course. It is definitively differentiated from Hurler syndrome by the *absence* of corneal clouding.

#### 4. Autoimmune and Inflammatory Diseases
*   **Sjogren's syndrome**: An autoimmune disorder that primarily destroys exocrine glands, leading to significant ocular pathology.
    *   Produces severe **keratoconjunctivitis**, which triggers eye discomfort, blurred vision, burning, and severe itching.
    *   Due to the loss of protective tears, patients are at a high risk for developing secondary infections and destructive ulcers of the cornea and conjunctivae.
*   **Systemic Autoimmune Disease (e.g., [[Sarcoidosis]])**: Ocular involvement is common and may manifest with **corneal opacities**, iritis, iridocyclitis, and [[glaucoma]], which can progressively lead to a total loss of vision.

### Summary Table: Corneal Findings by Disease

| Disease | Corneal Manifestation | Pathogenesis / Clinical Note |
| :--- | :--- | :--- |
| **Congenital Syphilis** | Interstitial keratitis | Major component of Hutchinson's triad alongside deafness and dental deformities. |
| **Wilson's disease** | Greenish-brown copper deposits | Accumulation strictly within Descemet's membrane. |
| **Hurler syndrome** | Corneal clouding | Accumulation of mucopolysaccharides directly obscures corneal clarity. |
| **Hunter syndrome** | *No* corneal clouding | A key distinguishing feature separating it from Hurler syndrome. |
| **Sjogren's syndrome** | Cornea ulcers and infections | Result of desiccation from autoimmune-induced keratoconjunctivitis. |

*Note: The provided sources do not contain a dedicated chapter detailing all primary isolated keratopathies (e.g., band keratopathy, bullous keratopathy). The notes above synthesize all specific corneal pathologies and systemic corneal manifestations explicitly detailed in the available text.*

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
