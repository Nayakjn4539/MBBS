---
status: pending
tags: []
subject: Biochemistry
topic: Prostaglandins
up: 448
---

# Eicosanoids 1

### Overview of [[Eicosanoids]]
Eicosanoids are highly potent, 20-carbon biologically active lipids derived from polyunsaturated fatty acids, primarily [[arachidonic acid]]. The name originates from the Greek word *eikosi*, meaning twenty. They function as local hormones (paracrine and autocrine signalling) through G-protein-coupled receptors to elicit diverse physiologic and pathologic responses, including inflammation, hypersensitivity, gastric integrity, and smooth muscle contraction. Unlike true endocrine hormones, they are not stored, are produced in minute amounts by almost all tissues, and have an extremely short half-life before being rapidly metabolized into inactive products.

> [!warning] Diagram Alert
> biosynthetic origins of eicosanoids from arachidonic acid showing cyclooxygenase and lipoxygenase branches

### Synthesis of Eicosanoids
The universal precursor for most human eicosanoids is arachidonic acid (an omega-6 fatty acid containing 20 carbons and 4 double bonds). 

1. **Precursor Release:** Arachidonic acid is normally stored esterified at the *sn-2* position of membrane [[phospholipids]] (mainly [[phosphatidylinositol]]). 
2. **Action of Phospholipase:** In response to varied stimuli (like increased intracellular calcium or trauma), the enzyme phospholipase A2 cleaves the membrane phospholipids to release free arachidonic acid.
3. **Divergent Pathways:** The free arachidonic acid is then funneled into two competing enzymatic pathways: the [[cyclooxygenase pathway]] and the [[lipoxygenase pathway]].

### The Cyclooxygenase Pathway
This pathway is responsible for the synthesis of prostanoids, which comprise the prostaglandins (PG), prostacyclins (PGI), and [[thromboxanes]] (TX). 

The key enzyme is prostaglandin H2 synthase (also known as cyclooxygenase or COX), an endoplasmic reticulum membrane-bound protein exhibiting two distinct catalytic activities:
*   **Cyclooxygenase activity:** Requires two molecules of molecular oxygen to cyclize arachidonic acid into the unstable endoperoxide PGG2.
*   **Peroxidase activity:** Requires reduced [[glutathione]] to rapidly convert PGG2 into PGH2.

PGH2 serves as the common precursor that cell-specific synthases convert into various prostaglandins and thromboxanes.

#### Isozymes of Cyclooxygenase
*   **COX-1 (Constitutive):** Produced in most tissues. Required for normal physiologic functions such as the maintenance of healthy gastric tissue, renal homeostasis, and [[Platelets|platelet aggregation]].
*   **COX-2 (Inducible):** Expressed in a limited number of tissues in response to inflammatory cytokines, growth factors, and endotoxins. It mediates the pain, heat, redness, swelling, and fever associated with inflammation.

### Major Classes of Prostanoids

#### 1. Prostaglandins (PG)
*   **Structure:** Characterized by a 5-carbon cyclopentane ring.
*   **Subtypes:** Labeled with capital letters (e.g., A, B, E, F) based on the substituents on the cyclopentane ring, and a subscript number (1, 2, 3) indicating the number of double bonds in the side chains.
*   **Functions:**
    *   **PGE2:** Causes vasodilation, protects the gastric mucosa by inhibiting gastric acid secretion, regulates renal blood flow, maintains the patency of the fetal ductus arteriosus, and acts on the hypothalamus to produce fever.
    *   **PGF2α:** Causes vasoconstriction, bronchoconstriction, and strongly stimulates uterine smooth muscle contraction (useful for the induction of labor and medical termination of pregnancy).

#### 2. Thromboxanes (TX)
*   **Structure:** Characterized by a 6-membered oxygen-containing heterocyclic ring (oxane ring).
*   **Functions (TXA2):** Primarily synthesized in platelets by thromboxane synthase. It acts as a highly potent vasoconstrictor and powerfully promotes platelet aggregation. 

#### 3. Prostacyclins (PGI)
*   **Functions (PGI2):** Primarily synthesized by the vascular endothelium lining blood vessels. It acts as a potent vasodilator and strongly inhibits platelet aggregation.

> **Mnemonic for Thromboxane vs. [[Prostacyclin]]:**
> **TXA2** = **T**hrombus **A**ccelerator (Creates clots, constricts vessels)
> **PGI2** = **P**latelet **G**athering **I**nhibitor (Prevents clots, dilates vessels)
> *The balance between these two dictates hemostasis and thrombosis risk.*

### The Lipoxygenase Pathway
This pathway operates in leukocytes, mast cells, and macrophages to convert arachidonic acid into linear eicosanoids without a ring structure: [[leukotrienes]] and [[lipoxins]].

*   **Enzyme:** 5-lipoxygenase (5-LOX) incorporates oxygen to form 5-HPETE, which is subsequently converted into leukotrienes.
*   **Leukotrienes (LT):** Characterized by three conjugated double bonds. 
    *   **LTB4:** A highly potent chemotactic agent that attracts neutrophils and causes the adhesion of white blood cells to vascular endothelium.
    *   **LTC4, LTD4, LTE4:** Collectively known as the slow-reacting substance of anaphylaxis (SRS-A). They mediate intense bronchoconstriction, vasoconstriction, and increased vascular permeability, playing a pivotal role in asthma and hypersensitivity (anaphylactic) reactions.
*   **Lipoxins (LX):** Conjugated tetrenes that act as anti-inflammatory, immunoregulatory mediators to help resolve inflammatory responses.

### Pharmacological Inhibitors of Eicosanoid Synthesis

| Drug / Agent Class | Target Enzyme | Mechanism / Clinical Effect |
| :--- | :--- | :--- |
| **Corticosteroids** (e.g., Cortisol, Prednisone) | Phospholipase A2 | Inhibits the release of arachidonic acid from membrane phospholipids, effectively shutting down both COX and LOX pathways. Strong systemic anti-inflammatory effect. |
| **[[Aspirin#Aspirin\|Aspirin]]** | Cyclooxygenase (COX-1 & COX-2) | Irreversibly inhibits COX by covalently acetylating a crucial serine residue in the active site. In low doses, selectively inhibits platelet TXA2 synthesis, offering cardioprotection. |
| **NSAIDs** (e.g., Ibuprofen, Indomethacin) | Cyclooxygenase (COX-1 & COX-2) | Reversibly bind to and competitively inhibit COX. Relieve pain, fever, and inflammation, but can cause gastric toxicity due to COX-1 inhibition. |
| **Coxibs** (e.g., Celecoxib) | COX-2 exclusively | Designed to specifically target inducible COX-2 for inflammation relief while sparing gastric-protective COX-1. Some withdrawn due to cardiovascular risks related to decreased PGI2. |
| **Zileuton** | 5-Lipoxygenase | Specifically blocks the lipoxygenase pathway, preventing the synthesis of asthma-inducing leukotrienes. |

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
