---
status: pending
tags: []
subject: Physiology
topic: Local Hormones
up: 976
---

# Prostaglandins

### Definition and Overview
Prostaglandins are a vital class of local hormones (autacoids) that exert profound physiological and pathophysiological effects near their site of synthesis. Unlike classic hormones that are released into the general circulation, they have short half-lives, are rapidly inactivated in various tissues, and act locally in a paracrine or autocrine manner. 

*   **Discovery:** They were first described by Von Euler in 1937 and were named "prostaglandins" because they were initially isolated and enumerated from the secretions of the [[prostate gland]]. 
*   **Structure:** Biochemically, they are 20-carbon unsaturated fatty acids that contain a cyclopentane ring.

### Synthesis and Isoenzymes
Prostaglandins, along with [[leukotrienes]], [[thromboxanes]], and [[lipoxins]], are derived from [[arachidonic acid]]. The synthesis of prostaglandins specifically relies on the cyclooxygenase (COX) enzyme pathway. 

> [!warning] Diagram Alert
> Flowchart showing the synthesis of prostaglandins from arachidonic acid via the cyclooxygenase (COX-1 and COX-2) pathways

There are two primary isoforms of the cyclooxygenase enzyme, each serving distinct physiological roles:

| Enzyme Isoform | Expression & Location | Primary Functions & Products |
| :--- | :--- | :--- |
| **COX-1** | Constitutively expressed in most tissues (e.g., endothelial cells, platelets, stomach). | Facilitates the production of prostacyclins (antithrombotic) in endothelial cells and thromboxane A2 (prothrombotic) in platelets. Produces protective prostanoids in the stomach. |
| **COX-2** | Inducible; activated primarily by inflammatory stimuli. | Drives the inflammatory response, pain, and fever. Also contributes to maintaining gastric mucosal protection alongside COX-1. |

### Physiological Actions
Because prostaglandins are synthesized in virtually all tissues (kidneys, lungs, GI tract, uterus, skin, etc.), their actions are highly diverse.

#### 1. Reproductive System
*   **Male Reproduction:** They are a major component of seminal vesicle secretions (contributing 60% to semen volume). Upon ejaculation into the female genital tract, they cause uterine contractions during coitus to help propel sperm toward the fallopian tubes. 
*   **Female Reproduction & Pregnancy:** They play a key role in regulating menstrual bleeding. During [[parturition]] (labor), prostaglandins stimulate highly vigorous contractions of the myometrium (uterine smooth muscle) to facilitate childbirth.

#### 2. Renal System
*   **Salt and Water Homeostasis:** PGE2 is the major prostanoid synthesized in the kidneys by renal medullary interstitial cells (RMICs), serving as a crucial paracrine regulator of salt and water balance. 
*   **Hemodynamics:** [[Prostacyclin]] (PGI2) and other prostaglandins are secreted by renal arterioles and glomeruli, influencing [[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]].

#### 3. Gastrointestinal (GI) System
*   **Mucosal Protection:** Both COX-1 and COX-2 facilitate the generation of protective prostanoids that defend the gastric mucosa against the destructive effects of stomach acid.
*   **Motility:** They significantly influence gastrointestinal motility and function. 

#### 4. Cardiovascular and Respiratory Systems
*   **Vascular Tone & Coagulation:** There is a delicate balance between prostacyclin (which promotes vasodilation and inhibits blood clots) and thromboxane A2 (which promotes vasoconstriction and platelet aggregation). 
*   **Respiratory Tract:** They regulate bronchial activity and broader respiratory functions, dynamically dictating airway smooth muscle tone. 

#### 5. Nervous System and Immunity
*   **Pain Sensitization:** Following tissue damage, local chemical mediators including prostaglandins and [[bradykinin]] are released. These agents directly activate or sensitize [[nociceptors]] (pain receptors), leading to [[hyperalgesia]] and allodynia.
*   **Neuromodulation:** They act as chemical messengers involved in neurotransmission within the brain.

> **Mnemonic for Prostaglandin Functions: PROST**
> **P**ain sensitization & Parturition (labor)
> **R**enal filtration & homeostasis
> **O**bstructs stomach acid damage (mucosal protection)
> **S**eminal fluid component (uterine contractions)
> **T**hromboxane balance (platelet aggregation)

### Applied Physiology and Clinical Pharmacology

#### Mechanism of NSAIDs
Nonsteroidal anti-inflammatory drugs (NSAIDs), such as [[aspirin]] and [[ibuprofen]], exert their therapeutic effects by inhibiting the cyclooxygenase enzymes. 
*   **Anti-inflammatory effect:** Achieved primarily through the inhibition of COX-2, which suppresses the inflammatory response and pain.
*   **Cardiovascular protection:** Low-dose aspirin selectively reduces the production of thromboxane A2 by platelets while having minimal effect on endothelial prostacyclin production. This shifts the balance toward an antithrombotic state, reducing the risk of blood clots. 

#### Adverse Effects of NSAIDs
Because both COX-1 and COX-2 are required to produce the prostanoids that protect the stomach, nonselective inhibition by NSAIDs damages the gastric mucosa. This pathophysiological disruption commonly leads to [[Upper GI bleeding|gastrointestinal bleeding]] and [[peptic ulcers]].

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
