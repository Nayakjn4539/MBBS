---
status: pending
tags: []
subject: Physiology
topic: Local Hormones
up: 977
---

# Eicosanoids

### Definition and Overview of Eicosanoids

Eicosanoids are a group of biologically active, 20-carbon unsaturated fatty acids containing a cyclopentane ring. They are derived from [[arachidonic acid]] and function primarily as local hormones (autocrine and paracrine signaling molecules). 

Unlike classic endocrine hormones, eicosanoids:
* Are synthesized in almost all tissues of the body rather than in specialized glands.
* Have extremely short half-lives and are rapidly inactivated near their site of synthesis.
* Exert their physiological effects locally on the cells that produce them or on adjacent cells.

> [!warning] Diagram Alert
> Flowchart demonstrating the synthesis of Eicosanoids from membrane phospholipids via Arachidonic Acid, splitting into the Cyclooxygenase (COX) and Lipoxygenase (LOX) pathways

### Classification and Biosynthesis Pathways

Eicosanoids are synthesized from arachidonic acid via two major enzymatic pathways:

#### 1. The [[Cyclooxygenase Pathway]] (COX)
This pathway produces [[Prostaglandins]] (PGs), Prostacyclins (PGIs), and [[Thromboxanes]] (TXs). It is regulated by two main isoforms of the cyclooxygenase enzyme:
* **COX-1 (Constitutive isoform):** Expressed in most tissues. It facilitates homeostatic functions such as gastric mucosal protection, renal blood flow regulation, and normal [[Platelets|platelet aggregation]].
* **COX-2 (Inducible isoform):** Upregulated by inflammatory stimuli, cytokines, and growth factors. It primarily mediates [[inflammation]], [[fever]], and pain.

#### 2. The [[Lipoxygenase Pathway]] (LOX)
This pathway produces [[Leukotrienes]] (LTs) and [[Lipoxins]]. 
* Primarily active in [[Functions of Blood\|leukocytes]] (such as mast cells, [[Neutrophil Structure and Function|eosinophils]], and [[Leukocyte Classification#Neutrophils|neutrophils]]).
* Initiated when specific allergens combine with IgE antibodies on cell surfaces.

---

### Major Classes of Eicosanoids and Their Functions

#### Prostaglandins (PGs)
First discovered in seminal fluid (originating from the [[prostate gland]] and [[seminal vesicles]]), prostaglandins mediate a vast array of physiological and pathological responses:
* **Gastrointestinal Tract:** PGE2 and PGI2 inhibit gastric acid secretion and stimulate the secretion of protective mucus and bicarbonate, forming the gastric mucosal barrier.
* **Reproductive System:** Prostaglandins in semen cause uterine contractions during coitus to aid sperm transport. Excess accumulation of PGs during the menstrual cycle leads to severe uterine contractions, causing [[dysmenorrhea]] (painful menstruation). 
* **Renal System:** PGE2 is synthesized by renal medullary interstitial cells and the macula densa, acting as a paracrine regulator of salt and water homeostasis and maintaining glomerular filtration rate (GFR).
* **Central Nervous System:** PGs act as neuromodulators, regulating sleep-wake cycles, neurotransmission, and mediating fever (pyrexia) in response to endogenous pyrogens.

#### Thromboxanes vs. Prostacyclins
These two eicosanoids operate in a delicate balance to regulate vascular tone and blood clotting:

| Feature | Thromboxane A2 (TXA2) | [[Prostacyclin]] (PGI2) |
| :--- | :--- | :--- |
| **Primary Source** | Platelets | Endothelial cells |
| **Synthesizing Enzyme** | COX-1 | COX-1 and COX-2 |
| **Vascular Effect** | Potent vasoconstriction | Potent vasodilation |
| **Hemostatic Effect** | Promotes platelet aggregation (Prothrombotic) | Inhibits platelet aggregation (Antithrombotic) |

#### Leukotrienes (LTs)
Leukotrienes are primary mediators of allergic responses and chronic inflammation.
* **Vascular & Respiratory Effects:** Induce intense bronchoconstriction, constrict arterioles, and increase vascular permeability (leading to edema).
* **Immune Effects:** Serve as powerful chemotactic factors, attracting neutrophils and eosinophils to sites of inflammation.
* **Associated Diseases:** Implicated in the pathophysiology of [[bronchial asthma]], [[allergic rhinitis]], [[acute respiratory distress syndrome]] (ARDS), [[Crohn disease]], [[ulcerative colitis]], and [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]].

---

### Applied Physiology and Clinical Significance

#### Mechanism of NSAIDs (Non-Steroidal Anti-Inflammatory Drugs)
Drugs like [[aspirin]], [[ibuprofen]], and [[indomethacin]] exert their therapeutic effects by inhibiting the cyclooxygenase enzymes.
* **Anti-inflammatory & Analgesic effects:** Achieved primarily through the inhibition of COX-2.
* **Gastrointestinal Side Effects:** Nonselective NSAIDs also inhibit COX-1, depriving the stomach of protective prostaglandins, making the patient highly susceptible to [[peptic ulcer disease]] and gastrointestinal bleeding.
* **Cardiovascular Protection:** Low-dose aspirin selectively irreversibly inhibits COX-1 in anucleate platelets (reducing Thromboxane A2), while endothelial cells can synthesize new COX to maintain Prostacyclin levels. This tips the balance toward anti-thrombosis, protecting against [[Myocardial Infarction)|myocardial infarction]] and [[Stroke and Rheumatic Heart Disease|stroke]].

#### Eicosanoids in Respiratory Disease
Because NSAIDs block the COX pathway, arachidonic acid metabolism can be shunted entirely down the lipoxygenase pathway in susceptible individuals. This overproduction of leukotrienes can trigger severe bronchospasm, known as aspirin-induced [[asthma]].

> **Mnemonic for Eicosanoid actions:**
> **P**rostaglandins = **P**ain, **P**yrexia (fever), **P**rotect stomach
> **T**hromboxane = **T**hrombosis (clotting)
> **L**eukotrienes = **L**ungs (bronchoconstriction) & **L**eukocyte attraction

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
