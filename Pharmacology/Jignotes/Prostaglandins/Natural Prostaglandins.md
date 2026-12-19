---
status: pending
tags: []
subject: Pharmacology
topic: Prostaglandins
up: 144
---

# Natural Prostaglandins

### Biosynthesis of Natural Prostaglandins
Natural prostaglandins are lipid-derived autacoids that act as local mediators in various physiological and pathological processes. They are synthesized continuously on demand rather than being stored in cells. 

*   **Precursor Mobilization:** The process begins when phospholipase A2 is activated by physical, chemical, or hormonal stimuli, releasing [[arachidonic acid]] from the cell membrane phospholipids.
*   **Cyclooxygenase Pathway:** The enzyme cyclooxygenase (both COX-1 and COX-2 isoforms) oxygenates arachidonic acid to form the unstable cyclic endoperoxide intermediates prostaglandin G2 (PGG2) and prostaglandin H2 (PGH2).
*   **Specific Synthases:** Prostaglandin H2 is rapidly converted by specific terminal synthases into the primary bioactive natural prostaglandins: prostaglandin E2 (PGE2), prostaglandin I2 (PGI2 or prostacyclin), prostaglandin F2 alpha (PGF2a), and prostaglandin D2 (PGD2).

> [!warning] Diagram Alert
> Flowchart showing the biosynthesis cascade from membrane phospholipids to arachidonic acid, down through the COX pathway to form PGE2, PGI2, PGF2a, and PGD2.

### Receptors for Natural Prostaglandins
All natural prostaglandins produce their cellular effects by binding to specific [[G Proteins|G protein-coupled receptors]] (GPCRs) located on the cell membrane. 

| Natural Prostaglandin | Primary Receptor | Intracellular Signaling Mechanism |
| :--- | :--- | :--- |
| **Prostaglandin E2 (PGE2)** | EP receptors (EP1, EP2, EP3, EP4) | EP1 couples to Gq (increases intracellular calcium). EP2/EP4 couple to Gs (increases [[Adenylyl Cyclase-cAMP System\|cAMP]]). EP3 couples to Gi (decreases cAMP). |
| **Prostaglandin I2 (PGI2)** | IP receptor | Couples to Gs (increases cAMP), leading to smooth muscle relaxation. |
| **Prostaglandin F2 alpha (PGF2a)** | FP receptor | Couples to Gq (increases intracellular calcium), leading to smooth muscle contraction. |
| **Prostaglandin D2 (PGD2)** | DP receptors (DP1, DP2) | DP1 couples to Gs; DP2/CRTH2 couples to Gi. |

### Physiological Actions by Organ System

#### 1. Cardiovascular System and Hemostasis
*   **[[Prostacyclin]] (PGI2):** Synthesized primarily by intact [[Mechanisms maintining Fluidity of Blood|endothelial cells]], PGI2 acts as a potent vasodilator and a strong inhibitor of [[Platelets\|platelet aggregation]]. It increases intracellular cAMP in platelets, preventing their activation. 
*   **Prostaglandin E2 (PGE2):** Exhibits vasodilatory properties in most vascular beds, contributing to the regulation of local blood flow.
*   **Prostaglandin D2 (PGD2):** Functions as a vasodilator and also inhibits platelet aggregation.

#### 2. Gastrointestinal Tract
*   **Cytoprotection:** Both PGE2 and PGI2 exert profound cytoprotective effects on the gastric mucosa.
*   They stimulate the secretion of protective mucin and bicarbonate from superficial epithelial cells.
*   PGE2 directly inhibits gastric acid secretion from [[parietal cells]] via EP3 receptors and maintains local mucosal blood flow.

#### 3. Reproductive System
*   **Uterus:** Both PGE2 and PGF2a strongly stimulate contraction of the myometrium. PGE2 also plays a critical role in cervical ripening (softening and dilating the cervix) prior to labor.
*   **Male Reproductive Tract:** PGE1 acts to relax the smooth muscle of the corpora cavernosa, facilitating penile erection.

#### 4. Central and Peripheral Nervous System
*   **Fever:** PGE2 is the principal mediator of pyresis; it is synthesized in the hypothalamus and raises the body's temperature set-point.
*   **Pain:** Prostaglandins, primarily PGE2 and PGI2, sensitize peripheral nociceptive nerve terminals to the painful effects of other chemical mediators like [[bradykinin]] and [[histamine]], resulting in [[hyperalgesia]].

### Clinical Preparations and Therapeutic Uses
Several synthetic formulations of natural prostaglandins are utilized in clinical practice.

| Drug Name (Natural Analog) | Clinical Indications | Major Side Effects |
| :--- | :--- | :--- |
| **Alprostadil (PGE1)** | Second-line treatment for [[erectile dysfunction]]; maintaining a [[patent ductus arteriosus]] in neonates with congenital heart defects awaiting surgery. | Penile pain, priapism, hypotension. |
| **Dinoprostone (PGE2)** | Used in obstetrics for cervical ripening, induction of labor, and as an abortifacient. | Uterine hyperstimulation, nausea, vomiting, fever. |
| **Epoprostenol (PGI2)** | Continuous IV infusion for the management of severe [[pulmonary arterial hypertension]]. | Flushing, headache, hypotension, jaw pain. |
| **Dinoprost (PGF2a)** | Induction of mid-trimester abortion. | Severe abdominal cramps, bronchoconstriction. |

> **Mnemonic for PGI2 actions:**
> **PGI2** = **P**latelet **G**athering **I**nhibitor (Prostacyclin prevents platelets from aggregating).

> **Mnemonic for PGE2 properties (The 4 P's):**
> **P**ain (Hyperalgesia)
> **P**yresis (Fever)
> **P**rotects gastric mucosa (Cytoprotection)
> **P**regnancy (Uterine contractions/Cervical ripening)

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
