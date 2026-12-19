---
status: pending
tags: []
subject: Pharmacology
topic: General Pharmacology Principles
up: 5
---

# Dosage Forms of Drugs - Liquid

### Overview of Liquid Dosage Forms

Liquid dosage forms are pharmaceutical formulations that contain one or more active drugs dissolved or suspended in a suitable liquid medium. The formulation of a specific dosage form is critical for safely delivering the drug to its intended site of action within the body. While the vast majority of drugs are solid molecules, some agentsâ€”such as [[Alcohol - Acute and Chronic|ethanol]], glyceryl trinitrate, [[propofol]], and castor oilâ€”are inherently liquids at room temperature. 

To avoid potentially dangerous medication errors when prescribing liquid preparations, the quantity must always be explicitly stated in standard units such as milliliters (abbreviated as "ml") or liters (abbreviated as "L"). 

> [!warning] Diagram Alert
> flowchart showing the classification of liquid dosage forms into oral, parenteral, and topical or inhalational preparations

### Classification of Liquid Dosage Forms

Liquid dosage forms can be classified by their intended routes of drug administration:

#### 1. Oral Liquid Preparations
These are intended to be taken by mouth and absorbed through the gastrointestinal tract.
*   **Oral solutions**: Clear liquid preparations containing one or more active ingredients completely dissolved in a suitable vehicle.
*   **Syrups**: Highly concentrated aqueous solutions containing sugar or sugar substitutes, frequently utilized in pediatric pharmacology for masking the taste of bitter drugs (e.g., paracetamol syrup).
*   **Elixirs**: Sweetened, hydroalcoholic solutions formulated for oral use, capable of dissolving both water-soluble and alcohol-soluble active ingredients.

#### 2. Parenteral Liquid Preparations (Injections)
Injections are sterile preparations formulated in an aqueous or oily medium, intended for systemic administration (e.g., subcutaneous, intramuscular, or intravenous routes).
*   **Aqueous solutions**: These are the *only* liquid form deemed safe for intravenous injection. 
*   **Suspensions**: Contain solid drug particles dispersed in a liquid vehicle. 
*   *Clinical Precaution*: Administering suspensions or oil-based mediums via the intravenous route is strictly contraindicated because the suspended particles and oils can cause a fatal [[embolism]].
*   **Powders for injection**: Drugs that degrade or are unstable in liquid form are supplied as dry powders in sealed powder vials; a sterile solvent is injected into the vial to dissolve or suspend the drug just before administration.

#### 3. Topical and Mucosal Liquid Preparations
*   **Drops and Sprays**: Applied directly to the mucous membranes for local action, commonly targeting the eyes, conjunctiva, ears, and nasal passages.
*   **Ophthalmic drops**: Liquid medications specifically formulated and sterilized for ocular conditions (e.g., topical timolol used in the management of [[glaucoma]]).

#### 4. Inhalational Liquids
*   **Aerosols and Mists**: Nonvolatile liquids and very fine particles can be aerosolized into a mist using a jet nebulizer (which utilizes pressurized air or oxygen) or a metered dose inhaler (which utilizes propellants like hydrofluoroalkane).
*   **Particle Size Dynamics**: The efficacy of an inhaled liquid preparation depends heavily on droplet size; droplets measuring 1-5 Âµm deposit optimally in the bronchioles, whereas larger particles settle in the [[oropharynx]] and are eventually swallowed.

### Clinical Advantages and Disadvantages

| Feature | Pharmacological Implication |
| :--- | :--- |
| **Advantages** | Faster drug absorption and higher bioavailability compared to solid dosage forms, since dissolution of a tablet or capsule is not required prior to absorption. |
| | Much easier to swallow, making them the preferred choice for pediatric patients and geriatric patients. |
| | Flexible dosing; precise dose titration is easily achieved using graduated syringes or measuring cups. |
| **Disadvantages** | Shorter shelf-life; some drugs are highly unstable in solution and must be maintained as a dry powder until reconstitution is required. |
| | Prone to dosing inaccuracies if the patient misunderstands the volume (e.g., confusing a written "l" for the number "1", or using non-standard household spoons). |

### Mnemonic for Liquid Dosage Forms

To easily remember the common classifications of liquid medications, use the mnemonic **S**uper **S**afe **I**njections **E**liminate **D**isease:
*   **S**olutions
*   **S**yrups / **S**uspensions
*   **I**njections (aqueous / oily mediums)
*   **E**lixirs
*   **D**rops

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
