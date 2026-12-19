---
status: pending
tags: []
subject: Pharmacology
topic: Prostaglandins
up: 141
---

# Prostaglandin Receptors

### Classification of Prostaglandin Receptors

Prostaglandins exert their physiological and pharmacological effects by binding to specific [[G Proteins\|G protein-coupled receptors]] ([[G Proteins|GPCRs]]) located on the cell membrane. These receptors are named and classified based on the specific endogenous prostaglandin that binds to them with the highest affinity. 

The major receptor families include:
*   **DP Receptors**: Bind Prostaglandin D2 (PGD2)
*   **EP Receptors**: Bind Prostaglandin E2 (PGE2)
*   **FP Receptors**: Bind Prostaglandin F2α (PGF2α)
*   **IP Receptors**: Bind [[Prostacyclin]] (PGI2)
*   **TP Receptors**: Bind Thromboxane A2 ([[Platelet Activating Factors|TXA2]])

> [!warning] Diagram Alert
> A flowchart showing the major prostaglandin types (PGD2, PGE2, PGF2α, PGI2, TXA2) binding to their respective GPCRs (DP, EP, FP, IP, TP) and their primary intracellular second messenger pathways.

### Receptor Subtypes and Signal Transduction

Because prostanoid receptors are GPCRs, they couple to different G proteins (Gs, Gi, or Gq) to mediate intracellular changes. This typically alters the levels of [[cyclic AMP]] ([[Adenylyl Cyclase-cAMP System\|cAMP]]) or intracellular [[calcium]].

**Mnemonic for G-protein coupling of Prostanoid Receptors:**
*“**Relaxing** is **Gs**, **Squeezing** is **Gq**, **Inhibiting** is **Gi**”*
*   *Relaxation (Gs)*: IP, EP2, EP4, DP1 (increase cAMP $\rightarrow$ relax smooth muscle)
*   *Squeezing/Contraction (Gq)*: TP, FP, EP1 (increase IP3/DAG/Ca2+ $\rightarrow$ contract smooth muscle)
*   *Inhibitory (Gi)*: EP3, DP2 (decrease cAMP)

#### Major Eicosanoid Receptors and Transduction

| Receptor Type | Endogenous Ligand | Primary G-Protein Coupling | Major Cellular Action |
| :--- | :--- | :--- | :--- |
| **DPr1** | PGD2 | Gs | Increases cAMP |
| **DPr2** (CHRT2) | PGD2, 15d-PGJ2 | Gi | Decreases cAMP |
| **EPr1** | PGE2 | Gq | Increases intracellular calcium |
| **EPr2** | PGE2 | Gs | Increases cAMP |
| **EPr3** (Isoforms I-VI) | PGE2 | Gi (also Gs, Gq) | Decreases cAMP (primarily) |
| **EPr4** | PGE2 | Gs | Increases cAMP |
| **FPr** | PGF2α | Gq | Increases intracellular calcium |
| **IPr** | PGI2 | Gs | Increases cAMP |
| **TPr** | TXA2 | Gq | Increases intracellular calcium |

### Specific Roles and Phenotypes of EP Receptors

PGE2 is the most versatile prostaglandin because it has four different receptor subtypes (EP1-EP4), which have widely varying physiological roles:

*   **EP1 Receptor**: Involved in the response of the colon to carcinogens.
*   **EP2 Receptor**: Plays a crucial role in [[ovulation]] and [[fertilization]]. It is also associated with salt-sensitive hypertension. Furthermore, it mediates age-associated maladaptive [[inflammation]] and cognitive decline by inducing an energy-deficient state in [[macrophages]] and microglia.
*   **EP3 Receptor**: Highly expressed on gastric parietal cells where it acts to inhibit gastric acid secretion. It is also located on thermosensitive neurons in the Adrenal Gland to trigger the pyretic response ([[fever]]) in response to [[pyrogens]]. Additionally, it mediates acute cutaneous inflammation.
*   **EP4 Receptor**: Maintains a [[patent ductus arteriosus]] in the fetus/neonate. Regulates bone mass and bone density in aged populations. It also promotes the bowel inflammatory response and protects against colon carcinogenesis.

### Specific Roles of Other Prostaglandin Receptors

#### DP Receptors (DP1 and DP2)
*   Mediate the effects of PGD2, being primarily involved in allergic asthma and allergic airway inflammation.
*   Play a role in inducing sleep; PGD2 acts on arachnoid trabecular cells in the basal forebrain to increase extracellular [[adenosine]], which facilitates the induction of sleep.

#### FP Receptors
*   Mediate the potent contractile effects of PGF2α on the myometrium (triggering uterine contraction) and bronchial smooth muscle (triggering bronchoconstriction).

#### IP Receptors
*   Mainly located in vascular smooth muscle and [[platelets]].
*   Binding of PGI2 (Prostacyclin) causes pronounced vasodilation and strongly inhibits platelet aggregation.
*   Involved in sensitizing nociceptive nerve terminals, leading to [[hyperalgesia]].

#### TP Receptors
*   Predominantly found on platelets and vascular smooth muscle.
*   Mediate the effects of TXA2, acting as a potent inducer of vasoconstriction and thrombus formation via platelet aggregation.

### Clinical Significance and Pharmacological Targeting

Drugs acting on these receptors are frequently utilized in clinical practice to mimic or block physiological pathways. Notable examples based on receptor action include:
*   **[[Misoprostol]]**: An EP receptor agonist (with affinity for EP3) used for cytoprotection to prevent NSAID-induced gastric ulcers and utilized in obstetrics for labor induction.
*   **Latanoprost**: An FP receptor agonist utilized as topical eye drops to reduce intraocular pressure in the treatment of [[glaucoma]].
*   **Epoprostenol**: An IP receptor agonist used to treat [[pulmonary arterial hypertension]] by promoting pulmonary vasodilation and inhibiting platelets.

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
