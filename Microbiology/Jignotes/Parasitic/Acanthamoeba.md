---
status: pending
tags: []
subject: Microbiology
topic: Parasitic
up: 277
---
# Acanthamoeba

## Overview & Habitat
*   It is a ubiquitous **free-living amoeba** that can be isolated from soil, fresh water, and brackish waters.
*   Pathogenic species causing human infection include *Acanthamoeba astronyxis*, *Acanthamoeba castellanii*, *Acanthamoeba culbertsoni*, and *Acanthamoeba polyphaga*.
*   **Trojan horse of the microbial world**: Approximately 20–24% of clinical and environmental isolates of *Acanthamoeba* harbor bacterial pathogens inside them, such as *[[Legionella]]* species, *Mycobacterium avium*, and *Listeria*.

## Morphology
*Acanthamoeba* exists in nature in two distinct morphological stages. Importantly, it **does not have a flagellated form** (which helps differentiate it from *[[Naegleria fowleri]]*).
![Acanthamoeba cyst vs trophozoite|380](https://media.springernature.com/lw685/springer-static/image/chp%3A10.1007%2F978-981-10-5212-5_2/MediaObjects/441445_1_En_2_Fig1_HTML.gif)
![Acanthamoeba cyst v/s trophozoite under microscope|490](https://www.caister.com/hsp/supplementary/acanthamoeba/gifs/b4.jpg)
### 1. Trophozoite Form
*   **Size**: Measures 15–25 µm (larger than *Naegleria*).
*   **Pseudopodia**: Characterized by spine-like or thorn-like pseudopodia known as **acanthopodia**.
*   **Internal Structures**: Contains a single [[nucleus]] with a central karyosome and lacks peripheral chromatin. A prominent nucleolus, contractile vacuole, and cytoplasmic vacuole are commonly observed.

### 2. Cyst Form
*   **Size**: Smaller, measuring 7–15 µm.
*   **Wall**: Characterized by a thick double wall consisting of an outer wrinkled **ectocyst** and an inner **endocyst**.
*   **Clinical Relevance**: Unlike *Naegleria*, *Acanthamoeba* cysts can be found in both infected tissue and [[cerebrospinal fluid]] (CSF).

## Pathogenesis and Clinical Syndromes
*Acanthamoeba* principally targets the [[central nervous system]] (CNS), skin, and the eye. The infection typically spreads via the **hematogenous route** (bloodstream) rather than direct neural invasion. 

*   **Granulomatous Amebic Encephalitis (GAE)**
    *   Occurs primarily as an **opportunistic infection** in immunocompromised individuals.
    *   Presents with a slower, subacute, or chronic progression compared to other amebic encephalitides.
    *   Results in a **space occupying lesion** in the brain.
*   **[[Acanthamoeba keratitis]]**
    *   A severe and painful infection of the [[cornea]].
    *   Most commonly seen in **contact lens** wearers following a traumatic **eye injury**. Contaminated contact lens solution is a frequent source.
*   **Cutaneous acanthamoebiasis**
    *   Presents as skin lesions and subcutaneous nodules, primarily affecting immunocompromised patients.

> **Mnemonic:** Remember **"ACE"** for the major *Acanthamoeba* manifestations:
> **A** - **Acanthamoeba keratitis**
> **C** - **Cutaneous acanthamoebiasis**
> **E** - **[[Arboviral Encephalitis|Encephalitis]]** (GAE)

## Laboratory Diagnosis

### 1. Cerebrospinal Fluid (CSF) Analysis
*   Characterized by **lymphocytosis** (unlike the neutrophilic predominance seen in bacterial meningitis or *Naegleria* infections).

### 2. Direct Microscopy
*   **Wet mount examination**: Examined using Organization Of Nervous System or **corneal scrapping** to demonstrate both cysts and trophozoites. A **[[phase contrast microscope]]** provides superior visualization of the acanthopodia and the double-layered cyst walls.
*   **Permanent Staining**: Performed on CSF and **brain biopsy** specimens.
    *   Stains used include **hematoxylin and eosin stain** (H&E) and **trichrome stain**.
    *   Helps visualize detailed internal morphology like the prominent nucleolus and vacuoles.

### 3. Culture
*   *Acanthamoeba* requires bacterial supplementation for growth. It is cultivated on **nonnutrient agar** plates coated with bacteria (such as *E. coli*).
*   The parasite detection rate is significantly improved when the CSF sample is cultured following filtration through a **cellulose membrane**.

### 4. Additional Diagnostic Methods
*   **Indirect fluorescent antibody technique (IFAT)**
*   **Molecular methods**: **[[Molecular Diagnostics|Polymerase chain reaction]] (PCR)** can be used for highly specific detection.
*   **Imaging methods**: **[[Computed Tomographyscan|Computed tomography]] (CT scan)** of the brain is used to detect space-occupying lesions.

## Treatment
*   **Granulomatous Amebic Encephalitis (GAE)**: Often fatal, and no highly effective standardized systemic treatment currently exists.
*   **Acanthamoeba keratitis**: Managed with topical agents. Effective topical treatments include:
    *   **[[Itraconazole]]**
    *   **[[Metronidazole]]**
    *   **Propamidine**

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
