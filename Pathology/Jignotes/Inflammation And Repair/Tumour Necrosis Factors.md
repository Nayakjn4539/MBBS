---
status: pending
tags: []
subject: Pathology
topic: Inflammation And Repair
up: 44
---

# Tumour Necrosis Factors

### **Tumour Necrosis Factor (TNF) in Inflammation and Repair**

Tumour Necrosis Factor (TNF) is a potent pro-inflammatory cytokine that plays a central role in both [[acute inflammation]] and [[chronic inflammation]], as well as in the subsequent processes of tissue repair and host defense. It is one of the principal mediators of the systemic inflammatory response syndrome (SIRS) and the acute-phase response.

#### **Cellular Sources and Stimuli**
*   **Major Source**: Activated [[macrophages]] and [[monocytes]].
*   **Minor Sources**: [[T lymphocytes]], mast cells, [[dendritic cells]], and [[Mechanisms maintining Fluidity of Blood|endothelial cells]].
*   **Triggers for Secretion**: 
    *   Microbial products (e.g., bacterial lipopolysaccharides or endotoxins).
    *   Immune complexes and T-cell mediated immune responses.
    *   Physical injury, [[hypoxia]], and products of necrotic cells.

> [!warning] Diagram Alert
> Flowchart illustrating the cellular sources of TNF, its target organs (brain, liver, endothelium, bone marrow), and its local and systemic physiological effects

#### **Biological Actions of TNF in Inflammation**

**1. Local Endothelial Activation**
TNF exerts profound effects on vascular endothelium, switching it from a passive, non-thrombogenic surface to an active, pro-inflammatory state.
*   **Adhesion Molecules**: Induces expression of selectins (E-selectin) and ligands for leukocyte integrins (e.g., ICAM-1, VCAM-1), facilitating leukocyte rolling and firm adhesion.
*   **Mediator Release**: Stimulates endothelial cells to secrete other [[Cytokines\|cytokines]] (like [[Cytokines|IL-1]] and IL-6) and [[chemokines]].
*   **Pro-coagulant Activity**: Decreases production of the anticoagulant thrombomodulin and increases production of pro-coagulant tissue factor, promoting localized [[thrombosis]] to isolate infections.

**2. Leukocyte Activation**
*   Enhances the microbicidal activities of [[Leukocyte Classification#Neutrophils|neutrophils]] and macrophages.
*   Primes neutrophils for heightened respiratory burst, generating [[reactive oxygen species]] (ROS) for pathogen destruction.
*   Stimulates production of [[nitric oxide]] (NO) and [[prostaglandins]].

**3. Systemic Acute-Phase Response**
When TNF reaches the systemic circulation, it produces widespread effects:
*   **Fever**: Acts as an endogenous pyrogen by stimulating the synthesis of prostaglandins in the Adrenal Gland.
*   **Hepatic Response**: Along with IL-6, stimulates the liver to synthesize acute-phase reactants such as [[C-Reactive Protein#C-Reactive Protein|C-reactive protein]] (CRP), [[fibrinogen]], and serum amyloid A (SAA).
*   **Bone Marrow**: Promotes the release of leukocytes, leading to [[leukocytosis]].

#### **Role in Tissue Repair and Fibrosis**
TNF is not only destructive but also orchestrates the healing process:
*   **Fibroblast Stimulation**: Promotes the proliferation of [[Scleroderma\|fibroblasts]] and stimulates [[Alveolar-Capillary Membrane|collagen]] synthesis.
*   **Angiogenesis**: Upregulates vascular endothelial growth factor (VEGF), promoting new blood vessel formation.
*   **Extracellular Matrix Remodeling**: Modulates the delicate balance between synthesis and degradation of the [[Pathogenesis of Atherosclerosis|extracellular matrix]] by upregulating matrix metalloproteinases (MMPs).

#### **Pathological Roles of TNF**

| Pathological Condition | Mechanism of Action |
| :--- | :--- |
| **[[Septic Shock]]** | Massive release of TNF in response to overwhelming infection causes systemic vasodilation, severe [[Postural Hypotension\|hypotension]], depressed myocardial contractility, and widespread microvascular thrombosis (disseminated intravascular coagulation). |
| **[[Clinical Aspects of Neoplasia#Cancer Cachexia\|Cancer Cachexia]]** | Chronic TNF secretion by tumour cells or host macrophages suppresses appetite and mobilizes lipids from adipose tissue, leading to profound weakness, muscle wasting, and weight loss. |
| **[[Granulomatous Inflammation]]** | TNF is critically required for the formation and maintenance of granulomas (e.g., confining [[Mycobacterium tuberculosis]]). Therapeutic blockade of TNF can cause reactivation of latent [[tuberculosis]]. |
| **[[Autoimmune Diseases]]** | Sustained TNF activity drives chronic tissue damage in conditions like[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]] and [[inflammatory bowel disease]] (e.g., [[Crohn's disease]]). |

#### **TNF and Cell Death Pathways**
TNF plays a highly specialized dual role in cell survival and death, mediated largely by binding to its receptor, TNFR1:
*   **[[Apoptosis]]**: Activation of TNFR1 can trigger the extrinsic (death receptor) pathway of apoptosis through the activation of caspase-8.
*   **[[Necroptosis]]**: If caspase activity is inhibited, TNFR1 signaling can alternatively trigger necroptosis (caspase-independent programmed necrosis) mediated by receptor-interacting protein kinases (RIP kinases). This induces an inflammatory form of cell death.

#### **Mnemonic for Functions of TNF**
**TNF ACTS**
**T** – **T**emperature regulation (Fever)
**N** – **N**eutrophil and endothelial activation
**F** – **F**ibroblast stimulation (promotes tissue repair)
**A** – **A**cute phase proteins (CRP, fibrinogen from liver)
**C** – **C**achexia in malignancy and chronic disease
**T** – **T**hrombosis (pro-coagulant effect on endothelium)
**S** – **S**hock (Septic shock via profound vasodilation)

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
