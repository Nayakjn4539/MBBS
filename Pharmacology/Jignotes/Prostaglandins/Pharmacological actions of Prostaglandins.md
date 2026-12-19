---
status: pending
tags: []
subject: Pharmacology
topic: Prostaglandins
up: 142
---

### Pharmacological Actions of Prostaglandins

> [!warning] Diagram Alert
> Flowchart demonstrating the biosynthesis of major prostaglandins from arachidonic acid via the cyclooxygenase pathway and their primary tissue targets

Prostaglandins (PGs) are locally acting lipid autacoids derived from [[arachidonic acid]] that exert widespread and diverse physiological and pharmacological effects across almost every organ system. Their effects depend on the specific PG and the type of receptor present on the target tissue.

#### 1. Cardiovascular System and Blood Vessels
*   **Vasodilation:** Prostaglandin E2 (PGE2), Prostaglandin I2 (PGI2 or [[prostacyclin]]), and Prostaglandin D2 (PGD2) are potent vasodilators. They decrease peripheral vascular resistance and can lower [[blood pressure]].
*   **Vasoconstriction:** Thromboxane A2 ([[Platelet Activating Factors|TXA2]]) and Prostaglandin F2α (PGF2α) act as strong vasoconstrictors.
*   **Microcirculation:** PGE2 increases vascular permeability, leading to [[edema]] and contributing to the cardinal signs of [[inflammation]].

#### 2. Platelets and Hemostasis
*   **Inhibition of Aggregation:** PGI2 (synthesized by intact [[Mechanisms maintining Fluidity of Blood\|endothelial cells]]) acts as a powerful inhibitor of [[Platelets\|platelet aggregation]] by elevating intracellular cyclic adenosine monophosphate ([[Adenylyl Cyclase-cAMP System|cAMP]]). PGD2 also inhibits platelet aggregation.
*   **Promotion of Aggregation:** TXA2 is highly thrombotic; it is synthesized by activated [[platelets]] and strongly induces platelet aggregation to form a hemostatic plug.
*   *Note:* The physiological balance between endothelial PGI2 and platelet TXA2 is critical for maintaining vascular patency and preventing spontaneous [[thrombosis]].

#### 3. Gastrointestinal Tract (GIT)
*   **Cytoprotection:** PGE2 and PGI2 exert a profound cytoprotective effect on the gastric mucosa.
*   **Acid Inhibition:** They directly inhibit gastric acid secretion from [[parietal cells]]. 
*   **Mucosal Defense:** They stimulate the secretion of protective mucin (via EP4 receptors) and bicarbonate (via EP1/2 receptors), while maintaining mucosal blood flow. 
*   **Smooth Muscle:** PGE2 and PGF2α stimulate longitudinal intestinal smooth muscle, increasing [[peristalsis]] and potentially causing colicky [[Chronic abdominal pain|abdominal pain]] and [[Epidemiology & control of acute diarrheal disease\|diarrhea]]. 

#### 4. Reproductive System (Uterus)
*   **Uterine Contraction:** The myometrium is highly sensitive to PGE2 (e.g., dinoprostone) and PGF2α (e.g., dinoprost), which cause potent uterine contractions. This effect forms the basis for their clinical use as [[oxytocics]] for the [[Amniotic Fluid Disorders|induction of labor]] or medical abortion.
*   **Cervical Ripening:** PGE2 applied locally promotes cervical ripening (softening, effacement, and dilation of the cervix) prior to labor.

#### 5. Respiratory System
*   **Bronchodilation:** PGE2 and PGI2 act on bronchial smooth muscle to cause bronchodilation.
*   **Bronchoconstriction:** PGF2α, PGD2, and TXA2 are potent bronchoconstrictors. Therefore, the use of PGF2α analogues must be carefully evaluated in patients with [[bronchial asthma]].

#### 6. Renal System
*   **Renal Blood Flow:** PGs (primarily PGE2 and PGI2) are synthesized in the [[kidney]] where they act as local vasodilators. They maintain renal blood flow and glomerular filtration rate ([[Measurement of GFR|GFR]]), especially in states of reduced actual circulatory volume.
*   **Diuresis:** They increase the excretion of water and sodium (natriuresis). 
*   *Note:* Blockade of these PGs by NSAIDs can lead to salt and water retention and [[Acute renal failure|renal failure]] in susceptible individuals.

#### 7. Central Nervous System (CNS) and Peripheral Nerves
*   **Fever (Pyresis):** PGE2 acts on the thermoregulatory center in the Adrenal Gland to elevate the body's temperature set-point, acting as the principal mediator of [[fever]].
*   **Pain (Hyperalgesia):** PGE2 and PGI2 sensitize peripheral nociceptive nerve terminals (pain receptors) to the actions of chemical mediators like [[bradykinin]] and [[histamine]]. This mechanism, known as [[hyperalgesia]], significantly lowers the threshold for pain perception.

#### 8. Eye
*   **Intraocular Pressure:** Analogues of PGF2α (such as latanoprost, bimatoprost, and travoprost) increase the uveoscleral outflow of [[aqueous humor]]. This action dramatically lowers intraocular pressure and is a primary therapeutic target in the management of open-angle glaucoma.

### Summary of Major Prostaglandin Effects

| Prostaglandin Type | Primary Tissue Targets | Major Pharmacological Actions |
| :--- | :--- | :--- |
| **PGE2** | Gastric mucosa, [[Uterus]], [[Nociceptors]], Hypothalamus | Gastric cytoprotection, uterine contraction, hyperalgesia, fever, vasodilation. |
| **PGI2** (Prostacyclin) | [[Blood vessels]], Platelets, Gastric mucosa | Potent vasodilation, inhibition of platelet aggregation, hyperalgesia. |
| **PGF2α** | Uterus, Bronchi, Eye | Uterine contraction, bronchoconstriction, increased aqueous humor outflow. |
| **TXA2** (Thromboxane A2) | Platelets, Blood vessels | Promotion of platelet aggregation, profound vasoconstriction, bronchoconstriction. |

> **Mnemonic to remember PGE2 and PGF2α functions:**
> **PGE**2 = **P**rotects **G**astric **E**pithelium / **P**ain & **P**yresis / **P**otent vasodilator.
> **PGF**2α = **P**regnancy **G**oes **F**orward (stimulates uterine contractions) / **P**ressure in eye Falls (Glaucoma).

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
