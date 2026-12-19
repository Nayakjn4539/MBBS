---
status: pending
tags: []
subject: Pharmacology
topic: General Pharmacology Principles
up: 7
---

# Dosage Forms of Drugs - Inhalational

### Inhalational Dosage Forms

Drugs administered via the respiratory tract can be used either for localized action on the bronchial tree or for rapid systemic absorption. 

#### General Characteristics
*   **Physical State:** The administered drugs can be gases (e.g., [[nitrous oxide]]), volatile liquids (e.g., [[halothane]], [[isoflurane]]), or aerosolized nonvolatile liquids and fine solid particles.
*   **Delivery Interfaces:** Administered utilizing a mouthpiece, [[Oxygen therapy#Face Mask|face mask]], hood, or endotracheal tube.
*   **Particle Size Significance:** The therapeutic efficacy of an aerosolized drug is highly dependent on its particle diameter:
    *   **1-5 Âµm diameter:** Optimal size; particles deposit effectively in the bronchioles.
    *   **>5 Âµm diameter:** Settle prematurely in the [[oropharynx]] and are often swallowed.
    *   **<1 Âµm diameter:** Remain suspended in the air and are exhaled out without settling.

> [!warning] Diagram Alert
> Flowchart illustrating the fate of inhaled drug particles based on their micrometer size, showing deposition in the oropharynx, bronchioles, or exhalation

#### Types of Inhalational Devices

##### 1. Pressurized Metered-Dose Inhalers (pMDIs)
*   **Mechanism:** Convenient, portable hand-held devices that deliver a precise, metered dose of the drug in aerosol spray form with each actuation.
*   **Propellants:** They utilize hydrofluoroalkane (HFA) as a propellant; the older chlorofluorocarbon (CFC) propellants have been banned due to their ozone-depleting effects.
*   **Usage Challenge:** Proper use requires exact coordination between device actuation and deep patient inspiration, a technique many patients struggle to master.
*   **Spacers:** A large volume chamber attached between the inhaler mouthpiece and the patient's mouth.
    *   **Advantages:** Eliminates the need for precise hand-breath coordination.
    *   Larger aerosol particles settle on the walls of the spacer rather than in the throat, which reduces the fraction of the drug that is swallowed.
    *   Decreases local adverse effects (such as oropharyngeal candidiasis associated with inhaled corticosteroids) and minimizes unwanted systemic exposure.

##### 2. Dry Powder Inhalers (DPIs)
*   **Examples:** Spinhaler, Rotahaler.
*   **Mechanism:** A capsule (e.g., rotacap) containing the medication in an ultra-fine powder form is inserted into the device. Upon actuation, the capsule is punctured, and the powder is aerosolized solely by the force of the patient's inspiratory airflow. 
*   *Note:* A propellant may also be used in certain spinhaler models.

##### 3. Nebulizers
*   **Characteristics:** Typically used at the patient's bedside to produce a continuous fine mist of the drug solution, making them bulkier and more expensive than pMDIs.
*   **Indications:** Highly preferred for managing acute severe asthma and chronic obstructive pulmonary disease ([[Chronic Bronchitis|COPD]]), and for delivering medication to young children and the elderly who lack the coordination required for inhalers. Multiple drugs can be nebulized and administered simultaneously.
*   **Types:**
    *   **Jet Nebulizers:** Generate a mist from the drug solution using pressurized air or oxygen.
    *   **Ultrasonic Nebulizers:** Utilize electrically vibrated crystals to generate the mist and do not require pressurized gas.

#### Clinical Applications and Examples
*   **General Anesthetics:** Nitrous oxide (gas), Halothane, Methoxyflurane, Enflurane, Isoflurane, and [[Desflurane]] (volatile liquids).
*   **Asthma and COPD Therapy:**
    *   **Bronchodilators:** $\beta_{2}$-adrenergic agonists (e.g., salbutamol, terbutaline, salmeterol, formoterol) and anticholinergics (e.g., ipratropium bromide, tiotropium bromide).
    *   **Anti-inflammatory agents:** Mast cell stabilizers (e.g., sodium cromoglycate) and [[glucocorticoids]] (e.g., fluticasone, beclomethasone, budesonide).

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
