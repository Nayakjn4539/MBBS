---
status: pending
tags: []
subject: Pharmacology
topic: Local Anesthetics
up: 372
---

# Surface Anesthetics - Soluble

### Overview of Surface (Topical) Anaesthesia

Surface anaesthesia (also known as topical anaesthesia) is achieved by the direct application of a local anaesthetic solution, spray, jelly, or cream to mucous membranes (such as the eye, nose, mouth, throat, tracheobronchial tree, esophagus, and genitourinary tract) or abraded skin. 
*   **Depth of Blockade:** Anaesthesia is entirely superficial and does not extend to submucosal structures.
*   **Motor Function:** Motor function remains completely intact.

> [!warning] Diagram Alert
> anatomical cross section showing the penetration depth of soluble surface anesthetics in mucous membranes versus intact skin

### Pharmacokinetics and Systemic Toxicity

Because these agents act near their site of administration, their pharmacokinetic characteristics dictate their systemic safety rather than their efficacy.
*   **Absorption Rate:** Soluble surface anaesthetics are rapidly absorbed from mucous membranes and abraded areas, but their absorption through intact skin is minimal. 
*   **Systemic Risk:** Blood concentrations of these drugs following instillation into the [[tracheobronchial tree]] can approach the levels attained during intravenous injection, carrying a high risk of systemic toxicity. Patients should be cautioned to expectorate excess solution to prevent excessive systemic absorption.
*   **Role of Vasoconstrictors:** The topical application of adrenaline (epinephrine) does not significantly prolong the duration of surface anaesthesia because of poor tissue penetration. However, the addition of [[Vasopressor Agents#Phenylephrine|phenylephrine]] can produce mucosal vasoconstriction and effectively prolong the anaesthetic effect.

### Specific Soluble Surface Anaesthetics

**1. [[Lidocaine]] (Lignocaine)**
*   **Formulations:** 2% to 10% solutions, jelly, viscous liquids, ointments, and sprays. 
*   **Clinical Uses:** Widely used for the nose, ear, eye, mouth, pharynx, urethra, and anal canal.
*   **Kinetics:** Peak anaesthetic effect occurs within 2 to 5 minutes and lasts for 30 to 45 minutes.
*   **Safety limit:** The maximum safe total dosage for topical application in a healthy adult is 300 mg.

**2. [[Cocaine]]**
*   **Formulations:** 1% to 4% solutions.
*   **Characteristics:** It is an ester of [[benzoic acid]] and the only naturally occurring local anaesthetic.
*   **Unique Action:** Uniquely produces both anaesthesia and intense local vasoconstriction by inhibiting the norepinephrine transporter (NET). This shrinking of the mucous membranes significantly decreases operative bleeding and improves surgical visualization.
*   **Clinical Uses:** Restricted primarily to the [[upper respiratory tract]] (nose, nasopharynx, mouth, throat, and ear). 
*   **Drawbacks:** High abuse potential, high central nervous system toxicity, and profound euphoric properties. 
*   **Safety limit:** The maximum safe total dosage for a healthy adult is 150 mg.

**3. Tetracaine (Amethocaine)**
*   **Formulations:** 1% to 2% drops or ointments.
*   **Kinetics:** Highly potent and toxic, with a slower onset of 3 to 8 minutes and a duration of 30 to 60 minutes.
*   **Safety limit:** The maximum safe total dosage for a healthy adult is 50 mg.

**4. Proparacaine and Benoxinate**
*   **Formulations:** Available as 0.5% and 0.4% solutions, respectively.
*   **Clinical Uses:** Used almost exclusively as an ophthalmic anaesthetic for procedures like ocular tonometry, cataract extraction, and foreign body removal.
*   **Advantages:** Extremely fast-acting (allows tonometry within 30 seconds) and causes minimal ocular irritation or allergic reactions compared to tetracaine.

### Eutectic Mixture of Local Anaesthetics (EMLA)

While soluble surface anaesthetics cannot penetrate intact skin, a specialized combination bridges this gap.
*   **Composition:** A mixture of 2.5% lidocaine and 2.5% prilocaine.
*   **Mechanism:** The combination has a lower melting point than its individual components, existing as an oil at room temperature that is capable of penetrating intact skin. 
*   **Application:** Applied as a cream under an occlusive dressing 30 to 60 minutes prior to the procedure.
*   **Depth of block:** Produces anaesthesia to a maximum depth of 5 mm.
*   **Clinical Uses:** Ideal for venipuncture and skin graft harvesting. 
*   **Contraindications:** Must **not** be used on mucous membranes or abraded skin due to rapid absorption and high risk of systemic toxicity.

### Summary of Soluble Surface Anaesthetics

| Drug | Typical Concentration | Max Adult Dose | Primary Application Sites | Distinctive Features |
| :--- | :--- | :--- | :--- | :--- |
| **Lidocaine** | 2% - 10% | 300 mg | Pharynx, trachea, urethra, intact skin (in EMLA) | Most versatile; available as spray, jelly, viscous solution |
| **Cocaine** | 1% - 4% | 150 mg | Nose, nasopharynx, mouth, ear | Produces inherent vasoconstriction; high abuse potential |
| **Tetracaine** | 1% - 2% | 50 mg | Eye, nose, throat, abraded skin | Highly potent; slower onset but longer duration |
| **Proparacaine** | 0.5% | N/A (Drops) | Eye (Cornea) | Extremely fast onset (30s); minimal ocular irritation |

### Mnemonics for Easy Recall

**To remember the key features of Cocaine:**
**C**onstricts blood vessels (unique vasoconstriction)
**O**nly naturally occurring local anaesthetic
**C**NS stimulation and euphoria
**A**buse potential is very high
**I**nhibits norepinephrine transporter (NET)
**N**ose and throat surgeries (primary use)
**E**ster-linked anaesthetic

**To remember the common Soluble Surface Anaesthetics:**
**"Please Let The Cocaine Be"**
*   **P**roparacaine
*   **L**idocaine
*   **T**etracaine
*   **C**ocaine
*   **B**enoxinate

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
