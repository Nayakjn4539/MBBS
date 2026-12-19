---
status: pending
tags: []
subject: Pathology
topic: Hemodynamic Disorders
up: 93
---

# Septic Shock

### Definition
Septic Shock is a catastrophic state of circulatory failure and profound cellular hypoxia resulting from a dysregulated host response to severe microbial infections. According to the Third International Consensus Definitions for Sepsis and Septic Shock, it is a life-threatening subset of sepsis characterized by endothelial activation, profound vasodilation, edema, disseminated intravascular coagulation, and metabolic derangements that substantially increase the mortality rate. 

### Etiology and Causative Organisms
Historically referred to as "endotoxic shock" because of its association with Gram-negative bacteria, it is now established that a variety of organisms can trigger Septic Shock. 

| Category | Specific Pathogens/Factors |
| :--- | :--- |
| **Gram-positive bacteria** (Most common cause) | *Staphylococcus aureus*, *Enterococcus* species, *Streptococcus pneumoniae* |
| **Gram-negative bacteria** | *Escherichia coli*, *Proteus*, *Klebsiella*, *Pseudomonas aeruginosa* |
| **Fungi** | *Candida* species, opportunistic fungal pathogens |
| **Other Microbes** | Protozoa, [[Rickettsiae]] (rarely) |
| **Superantigens** | Polyclonal T-lymphocyte activators causing massive cytokine release (e.g., in [[Toxic Shock Syndrome]]) |

### Pathogenesis
The pathogenesis of Septic Shock is a complex, dynamic interplay between microbial components, the host's innate immune system, the endothelium, and the coagulation cascade. 

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of septic shock, starting from microbial PAMPs to innate immune activation, endothelial injury, vasodilation, disseminated intravascular coagulation (DIC), and culminating in Multi-Organ Dysfunction Syndrome (MODS)

**1. Recognition of Microbes and Immune Activation**
*   Infectious agents release Pathogen-Associated Molecular Patterns (PAMPs), such as [[Septic Shock|endotoxin]] (lipopolysaccharide) from Gram-negative bacteria or peptidoglycans from Gram-positive bacteria.
*   PAMPs are recognized by Toll-like receptors (TLRs) and Nucleotide Polymerization Domain proteins (NOD1, NOD2) on the surface of [[monocytes]], [[macrophages]], and [[Leukocyte Classification#Neutrophils|neutrophils]].
*   This interaction triggers a massive release of pro-inflammatory cytokines, most importantly Tumor Necrosis Factor (TNF), Interleukin-1 (IL-1), Interleukin-6 (IL-6), and Interferon-gamma (IFN-γ).

**2. Endothelial Activation and Injury**
*   Cytokines profoundly alter [[Mechanisms maintining Fluidity of Blood|endothelial cells]], leading to the loosening of endothelial tight junctions. 
*   This causes increased vascular permeability, resulting in the leakage of protein-rich fluid into the extravascular space (tissue edema) and drastically reducing the effective circulating blood volume.

**3. Vasodilation and Hypotension**
*   Activated macrophages and endothelial cells upregulate Nitric Oxide Synthase (iNOS), producing high levels of [[Nitric Oxide]] (NO).
*   Along with other vasoactive inflammatory mediators like Complement component 3a (C3a), Complement component 5a (C5a), and Platelet-Activating Factor (PAF), NO causes severe systemic smooth muscle relaxation and vasodilation. This manifests clinically as systemic [[Postural Hypotension|hypotension]].

**4. Coagulation Abnormalities**
*   The pro-inflammatory state shifts the vascular endothelium to a procoagulant phenotype.
*   *Increased coagulation:* Cytokines induce increased production of Tissue Factor (TF), triggering the extrinsic coagulation cascade.
*   *Decreased anticoagulation:* There is a reduction in the synthesis of Tissue Factor Pathway Inhibitor (TFPI), thrombomodulin, and [[Protein C]].
*   *Decreased fibrinolysis:* The expression of Plasminogen Activator Inhibitor-1 (PAI-1) is increased.
*   The simultaneous activation of thrombin and impairment of clot breakdown leads to widespread microvascular thrombosis, contributing to Disseminated Intravascular Coagulation (DIC) and compounding tissue hypoperfusion.

**5. Metabolic Derangements**
*   Cellular hypoxia and systemic inflammation lead to [[Metabolic Syndrome|insulin resistance]], [[Diabetes Mellitus|hyperglycemia]], and impaired cellular metabolism.
*   Tissues shift to anaerobic glycolysis, resulting in profound [[Metabolic Acidosis|lactic acidosis]].

### Morphologic Changes in Organs
The cellular and tissue effects of Septic Shock are primarily driven by hypoxic injury and microvascular thrombosis. 

| Organ | Characteristic Pathologic Findings |
| :--- | :--- |
| **Kidneys** | [[Acute kidney Injury\|Acute Tubular Necrosis]] (ATN) characterized by swollen, necrotic tubular epithelial cells and muddy brown granular casts; interstitial edema. |
| **Lungs** | Diffuse Alveolar Damage (DAD) leading to [[Acute Respiratory Distress Syndrome]] (ARDS) or "shock lung"; formation of hyaline membranes. |
| **Adrenal Glands** | Cortical lipid depletion (due to stress); massive bilateral hemorrhagic necrosis leading to acute adrenal insufficiency ([[Waterhouse-Friderichsen syndrome]], classically seen in meningococcal septicemia). |
| **Heart** | Subendocardial hemorrhages; focal contraction band necrosis and myocardial depression. |
| **Liver** | Centrilobular necrosis (Zone 3); massive fatty change (steatosis). |
| **Brain** | Hypoxic encephalopathy; neuronal necrosis (red neurons), blurring of gray-white matter junctions. |
| **Systemic Microvasculature** | Widespread fibrin thrombi typically visualized in kidney glomeruli and other microvascular beds (indicative of DIC). |

### Clinical Features
Unlike hypovolemic or cardiogenic shock which present with cold, clammy skin due to compensatory vasoconstriction, the early stage of Septic Shock presents uniquely.

*   **Early Phase:** Warm, flushed skin (due to profound cutaneous vasodilation), fever, chills, bounding pulse.
*   **Progressive Phase:** Rapid, thready pulse, shallow and sighing respiration, mental status changes (drowsiness, stupor), severe hypotension, and decreased urinary output (oliguria/anuria < 30 ml/hour).

### Complications
The end-stage result of unchecked Septic Shock is an irreversible state of multiorgan failure. 

*Mnemonic to remember the major life-threatening complications of shock:* **ADAM**
*   **A** - Acute Respiratory Distress Syndrome (ARDS)
*   **D** - Disseminated Intravascular Coagulation (DIC)
*   **A** - [[Acute Renal Failure]] (ARF)
*   **M** - Multi-Organ Dysfunction Syndrome (MODS)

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
