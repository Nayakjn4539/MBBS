---
status: pending
tags: []
subject: Pharmacology
topic: General Pharmacology Principles
up: 4
---

# Dosage Forms of Drugs - Solid

# Solid Dosage Forms of Drugs

A dosage form is the final physical form in which a medication is produced and dispensed to a patient. It consists of the active pharmaceutical ingredient combined with inactive excipients (diluents, preservatives, vehicles) formulated into a specific recipe. Solid dosage forms are the most commonly used preparations in clinical practice due to their stability, ease of administration, and accurate dosing.

> [!warning] Diagram Alert
> Flowchart classifying the different types of solid dosage forms (Tablets, Capsules, Powders, Lozenges/Troches, Suppositories) with their respective subtypes.

### 1. Tablets
Tablets are solid discs or distinctive shapes containing compressed drug powders and excipients. They are the most widely prescribed dosage form.
*   **Scored Tablets**: Contain a groove or indented line. *Clinical Pearl:* Only scored tablets should be broken into 1/2 or 1/4 to adjust the dose.
*   **Coated Tablets**: Covered with a special coating to mask taste, protect the drug from stomach acid, or protect the stomach from the drug. *Clinical Pearl:* Coated tablets must **never** be crushed or divided.
*   **Gastrointestinal Therapeutic System (GITS)**: A highly advanced osmotic tablet designed for slow, constant drug delivery. 
    *   *Mechanism:* When the tablet reaches the gut, water enters through a semipermeable membrane. An internal osmotic layer swells and gradually pushes the drug out of a tiny laser-drilled orifice.
    *   *Examples:* Iron preparations, [[Prazosin]].

### 2. Capsules
Capsules consist of a solid preparation where the drug (in powder, granular, or liquid form) is enclosed in a hard or soft soluble shell, typically made of gelatin. 
*   They mask the unpleasant taste or odor of the drug.
*   *Clinical Pearl:* Like coated tablets, capsules should generally not be opened, chewed, or divided unless specifically instructed, as this can alter the absorption kinetics or cause irritation.

### 3. Powders
Powders present the drug in a dry, finely pulverized state. They are versatile and can be formulated for internal or external use.
*   **Oral Powders**: Usually packed in separate wrappers or sachets for individual dosing (e.g., oral rehydration salts). Because each dose requires separate packaging, they are less convenient for routine daily medications.
*   **Topical Powders** (also known as Dusting powders): Supplied in bulk within plastic or metallic containers with perforated lids for sprinkling onto the skin. Used for skin conditions (e.g., ulcers, [[burns]], itching dermatoses).
*   **Effervescent Powders**: Contain the active drug mixed with granulated [[sodium bicarbonate]] and either citric acid or tartaric acid. When dissolved in water, they react to liberate carbon dioxide (bubbling effect), masking the taste and aiding in rapid dissolution.

### 4. Lozenges and Troches
Lozenges and troches are solid, often flavored preparations designed to be held in the mouth or pharynx.
*   They are intended to dissolve or disintegrate slowly.
*   Used primarily for local action in the [[oral cavity]] or throat (e.g., soothing a pharyngitis via a demulcent effect).

### 5. Suppositories
Suppositories are specially shaped solid dosage forms intended for insertion into bodily cavities (most commonly the rectum, but also the [[vagina]] or [[urethra]]).
*   They are formulated to melt, soften, or dissolve at body temperature.
*   *Indications:* Useful for local treatment (e.g., painful piles, anal fissures) or for systemic absorption when oral administration is not feasible (e.g., patient is vomiting or unconscious).

---

### Summary of Key Solid Dosage Forms

| Dosage Form | Distinguishing Characteristic | Key Clinical Instruction |
| :--- | :--- | :--- |
| **Tablet** | Compressed powder; can be scored or coated | Do not divide unless scored; never crush enteric-coated types. |
| **Capsule** | Drug enclosed in a gelatin shell | Swallow whole; do not chew or open. |
| **Powder** | Finely pulverized dry drug | Dissolve in water (effervescent/oral) or sprinkle directly (topical). |
| **Lozenge / Troche** | Flavored disc meant to dissolve in the mouth | Let dissolve slowly; do not swallow whole or chew. |
| **Suppository** | Melts at body temperature in body cavities | Insert into rectum/vagina/urethra; store in a cool place to prevent melting. |

---

### Mnemonic for Solid Dosage Forms

To easily remember the main solid dosage forms, think of the phrase:
**"C**lever **P**harmacists **T**each **S**tudents **L**ots of **T**hings**"**

*   **C** = **Capsules**
*   **P** = **Powders**
*   **T** = **Tablets**
*   **S** = **Suppositories**
*   **L** = **Lozenges**
*   **T** = **Troches**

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
