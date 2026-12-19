---
status: pending
tags: []
  [
    ReactiveSystemicAmyloidosis,
    SecondaryAmyloidosis,
    AAProtein,
    SerumAmyloidAssociatedProtein,
    ChronicInflammation,
    AppleGreenBirefringence,
    CongoRedStain,
    NephroticSyndrome,
    Macrophage,
  ]
subject: Pathology
topic: Diseases Of The Immune System
up: 195
---

# Reactive Systemic Amyloidosis (Secondary Amyloidosis)

### Definition and Basic Characteristics

`Reactive systemic amyloidosis (previously known as secondary amyloidosis) is a systemic disease characterized by the extracellular deposition of misfolded `AA protein fibrils across various organs and tissues. This pattern of [[amyloidosis]] typically occurs as a secondary complication to an underlying chronic inflammatory condition or chronic infectious disease.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Reactive Systemic Amyloidosis, starting from chronic inflammation to IL-1/IL-6 release, liver stimulation, SAA production, macrophage processing, and finally AA amyloid tissue deposition.

### Biochemical Composition

- **Fibril Protein:** The deposits are composed of `AA protein` (Amyloid-Associated protein), which has a molecular weight of 8.5-kD.
- **Precursor Protein:** The AA fibril is derived from a larger serum precursor protein called `Serum Amyloid-Associated protein (SAA), which has a molecular weight of 12.5-kD.
- **Circulation:** In the blood, SAA circulates tightly bound to `High-density lipoprotein 3 (HDL3).
- **Nature of Precursor:** SAA is an `acute phase reactant protein synthesized primarily in the `liver, and its levels rise significantly during chronic inflammation and tissue trauma.

### Etiology and Associated Conditions

Historically, chronic infections were the most common triggers, but with the advent of effective `antibiotic therapy, autoimmune and chronic inflammatory diseases have taken precedence.

**Mnemonic to remember common causes:** **"CHART"**

- **C** - Chronic inflammatory bowel disease ([[Crohn disease]], [[ulcerative colitis]]).
- **H** - [[Hodgkin lymphoma]] and **H**eroin abuse (subcutaneous injection or "skin-popping" leading to chronic skin infections).
- **A** - [[Autoimmune diseases]] [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]] is currently the most frequently associated condition; [[ankylosing spondylitis]] is another).
- **R** - [[Renal cell carcinoma]] (along with other specific solid tumors).
- **T** - [[Tuberculosis]] (and other chronic suppurative infections like [[bronchiectasis]] and [[chronic osteomyelitis]]).
- _Note:_ `Familial Mediterranean fever, an autosomal recessive autoinflammatory syndrome, also features extensive systemic AA amyloid deposition due to recurrent inflammation.

### Pathogenesis

The mechanism of `tissue injury and `amyloid deposition follows a specific sequence of inflammatory and biochemical events:

1.  **Chronic Stimulus:** Persistent `tissue damage or infection triggers continuous activation of the `immune system.
2.  **Cytokine Release:** Activated cells release pro-inflammatory cytokines, specifically `Interleukin-1 (IL-1) and `Interleukin-6 (IL-6).
3.  **Hepatic Synthesis:** These cytokines stimulate [[Bilirubin Metabolism|hepatocytes]] to massively upregulate the synthesis and secretion of the precursor `SAA protein.
4.  **Proteolysis:** [[Macrophages]] residing in tissues anatomically close to the deposition sites attempt to degrade the SAA protein.
5.  **Fibril Formation:** Due to a defect in complete degradation or an overwhelming substrate load, limited proteolysis by macrophage enzymes cleaves SAA into insoluble `AA protein` fibrils.
6.  **Tissue Deposition:** Non-fibrillar components like Amyloid P component (AP) and [[glycosaminoglycans]] (GAGs) aid in the folding and aggregation of these fibrils in the `extracellular space.

### Morphologic Features and Organ Involvement

Reactive systemic amyloidosis is characterized by widespread organ involvement. Deposits cause pressure atrophy on adjacent cells without inciting an inflammatory response.

#### Organ-Specific Pathology

- **[[Kidney]]:** The most commonly and severely affected organ. Amyloid initially deposits in the `mesangium and along the `glomerular basement membrane, eventually obliterating the glomerular tuft. This leads to heavy [[proteinuria]],[[General Medicine/Jignotes/Renal/Nephrotic Syndrome]]], and eventually [[Acute renal failure|renal failure]].
- **`Liver`:** Deposits begin in the `space of Disse and progressively compress adjacent `hepatocytes`and`hepatic sinusoids. This leads to massive [[Chronic Liver Disease|hepatomegaly]], though remarkably, liver function usually remains preserved.
- **[[Spleen]]:** Splenomegaly is common. Deposition occurs in two distinct macroscopic patterns:
  - _`Sago spleen:_ Amyloid targets the `splenic follicles (white pulp), appearing as tapioca-like pale granules.
  - _`Lardaceous spleen:_ Amyloid deposits primarily in the `splenic sinuses and `red pulp, forming large, map-like, waxy areas.
- **Other Sites:** [[Lymph nodes]], [[Adrenal Glands - Anatomy and Physiology|adrenal glands]], and [[thyroid gland]] are also typically involved.

### Histochemical Staining and Laboratory Diagnosis

Accurate diagnosis relies on `tissue biopsy and specialized stains. Common biopsy sites include the `kidney`, `rectal mucosa, gingival tissue, and `abdominal fat pad.

| Staining Technique                           | Microscopic Appearance                                   | Diagnostic Significance                                                                                                               |
| :------------------------------------------- | :------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------ |
| **Hematoxylin and Eosin stain (H&E)**    | Amorphous, eosinophilic, structureless `hyaline material | Non-specific screening; identifies extracellular deposits.                                                                            |
| **Congo red stain (Light Microscopy)**   | Pink to red coloration of deposits                       | Detects the presence of `amyloid.                                                                                                     |
| **`Congo red stain` (Polarized Microscopy)** | Characteristic `apple-green birefringence                | Confirms cross-β-pleated sheet structure; gold standard for `amyloidosis`.                                                            |
| **Potassium permanganate test**          | Congo red positivity is lost (turns negative)            | Highly specific for [[AA related Amyloidosis\|AA amyloid]] (differentiates it from AL amyloid, which resists permanganate digestion). |

### Clinical Manifestations

- Early stages are often asymptomatic or present with non-specific features like weakness, `weight loss, and [[syncope]].
- Renal involvement manifests as `albuminuria, progressing to `nephrotic syndrome`and[[uremia]].
- `Hepatomegaly` and `splenomegaly are detected on physical examination, with the organs feeling firm and having a waxy consistency.
- End-stage disease often culminates in death due to [[chronic renal failure]] or complicating `infections.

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
