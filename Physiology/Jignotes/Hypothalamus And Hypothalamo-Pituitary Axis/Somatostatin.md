---
status: pending
tags: []
subject: Physiology
topic: Hypothalamus And Hypothalamo-Pituitary Axis
up: 839
---

# Somatostatin

### Somatostatin (Growth Hormone-Inhibiting Hormone)

Somatostatin is a versatile, widely distributed inhibitory peptide hormone and [[Neurotransmitter Exocytosis|neurotransmitter]]. In the context of the hypothalamo-pituitary axis, it is primarily known as the growth hormone-inhibiting hormone (GHIH). It acts as the universal "off switch" in the endocrine system and [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].

#### Synthesis and Sources
Somatostatin is synthesized in multiple locations across the body, functioning in an endocrine, paracrine, and neurocrine capacity:
*   **Hypothalamus:** Secreted by neurons located in the periventricular nuclei. It travels via the hypothalamo-hypophyseal portal vessels to the anterior pituitary gland.
*   **[[Pancreas]]:** Secreted by the D cells (delta cells) of the [[islets of Langerhans]].
*   **Gastrointestinal Tract:** Secreted by D cells and enteric neurons throughout the stomach and intestines.
*   **[[Central Nervous System]]:** Found in various brain regions where it acts as a neuromodulator affecting cognitive functions and locomotor activity.

> [!warning] Diagram Alert
> Flowchart depicting the synthesis locations of somatostatin and its target organs including the anterior pituitary, pancreas, and GI tract

#### Structure and Receptors
*   **Chemical Structure:** Exists primarily in two biologically active forms:
    *   **SS 14:** A 14-amino acid polypeptide (predominant in the central nervous system).
    *   **SS 28:** A 28-amino acid polypeptide (more active in inhibiting [[insulin]] secretion in the pancreas).
*   **Receptors:** Binds to a family of five G-protein-coupled receptors (**SSTR1** through **SSTR5**).
    *   **SSTR2:** Primarily mediates the inhibition of [[growth hormone]] (GH) secretion and cognitive effects in the brain.
    *   **SSTR5:** Primarily mediates the inhibition of insulin secretion.

#### Mechanism of Action
Somatostatin exerts its inhibitory effects via **G-protein-coupled receptors (GPCRs)** that are linked to inhibitory G proteins ($G_i$). 
1. Binding to the receptor activates the $G_i$ protein.
2. This inhibits the enzyme adenylate cyclase.
3. Inhibition leads to a decrease in the intracellular formation of **[[cyclic AMP]] (cAMP)**.
4. Decreased cAMP levels inhibit various downstream protein kinases, ultimately suppressing hormone exocytosis and cellular activity.

#### Physiological Actions
The overarching theme of somatostatin is widespread physiological inhibition. 

| Organ/System | Target Cells/Hormones | Primary Inhibitory Effects |
| :--- | :--- | :--- |
| **Anterior Pituitary** | [[Somatotropes]], [[Thyrotropes]] | Inhibits the secretion of growth hormone (GH) and [[thyroid-stimulating hormone]] (TSH). |
| **Pancreas** | [[Beta cells]], [[Alpha cells]], [[F cells]] | Strongly inhibits the secretion of insulin and [[glucagon]]. Also inhibits [[pancreatic polypeptide]]. Acts locally via [[paracrine signaling]]. |
| **Gastrointestinal Tract** | [[Parietal cells]], G cells, Gallbladder smooth muscle | Inhibits gastric acid secretion and [[gastrin]] release. Slows [[gastric emptying]]. Inhibits [[cholecystokinin]] (CCK) secretion, reducing gallbladder contraction. |
| **Central Nervous System** | Neurons | Acts as a neurotransmitter/neuromodulator influencing sensory input, locomotor activity, and cognitive function. |

#### Regulation of Secretion
The secretion of somatostatin from the pancreas and gastrointestinal tract is increased by factors typically associated with nutrient ingestion:
*   **Stimulators:**
    *   Elevated blood [[glucose]]
    *   High levels of [[amino acids]] (especially [[arginine]] and [[leucine]])
    *   Gastrointestinal hormones such as cholecystokinin (CCK)
*   **Inhibitors:** 
    *   Insulin (via intra-islet paracrine feedback)

*Mnemonic for Somatostatin action:* 
**Somato-STOP-in** – It puts a **STOP** to everything it touches: **S**omatotropin (GH), **T**hyrotropin (TSH), **O**ther hormones (Insulin/Glucagon), and **P**eristalsis/digestion. 

#### Clinical Significance & Applied Physiology

*   **[[Neuroendocrine Neoplasms#Somatostatinoma|Somatostatinoma]]:** A rare neuroendocrine tumor of the pancreatic D cells that autonomously secretes excessive somatostatin. 
    *   *Classic Triad of Symptoms:* 
        1.  **[[Diabetes Mellitus|Hyperglycemia]] / Diabetes Mellitus:** Due to profound inhibition of insulin secretion.
        2.  **[[Cholelithiasis]] (Gallstones):** Due to the inhibition of cholecystokinin (CCK), leading to biliary stasis and decreased gallbladder contraction.
        3.  **[[Bile Salts|Steatorrhea]] / Dyspepsia:** Due to decreased gastric acid secretion, slowed gastric emptying, and impaired pancreatic exocrine secretion.
*   **Pharmacological Analogues (Octreotide):** Synthetic, long-acting analogues of somatostatin (e.g., octreotide) are widely used clinically:
    *   To treat **[[Acromegaly]]** and **[[Gigantism]]** (by inhibiting excess growth hormone secretion).
    *   To control bleeding from **[[Esophageal varices]]** (by causing splanchnic vasoconstriction and reducing portal blood flow).
    *   To manage symptoms of **[[Stomach - Carcinoid Syndrome|Carcinoid syndrome]]** and **VIPomas** (by inhibiting the release of vasoactive amines and peptides).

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
