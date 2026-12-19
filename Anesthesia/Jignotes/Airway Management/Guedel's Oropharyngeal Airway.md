---
status: pending
tags: []
subject: Anesthesia
topic: Airway Management
up: 17
---

# Guedel's Oropharyngeal Airway

## Purpose and Clinical Significance
The primary function of the Guedel's oropharyngeal airway is to relieve and prevent upper airway obstruction in an unconscious or anesthetized patient. When a patient loses consciousness, the relaxation of the genioglossus and other upper airway muscles causes the tongue and the epiglottis to fall backward against the posterior pharyngeal wall. The Guedel's airway follows the natural curvature of the tongue, physically displacing it anteriorly to maintain a patent air channel. It is the most commonly used artificial airway for this purpose.

## Structural Components
* **Flange**: Rests securely outside the patient's lips to prevent the device from slipping entirely into the oral cavity and causing obstruction.
* **Bite Block**: A reinforced, rigid segment positioned between the teeth to prevent the patient from biting down. This protects the airway channel from being crushed and can also be used to prevent a patient from biting an adjacent endotracheal tube.
* **Airway Channel**: The curved, hollow body that conforms to the shape of the tongue and palate, allowing unobstructed gas flow.

## Proper Sizing
Choosing the correct size is absolutely critical. An incorrectly sized oropharyngeal airway can be more dangerous than having no airway at all. 

### Measurement Techniques
To determine the correct length at the bedside, use one of the following accepted anatomical landmarks:
1. Measure from the **angle of the mouth** to the **tragus of the ear**.
2. Measure from the **angle of the mouth** to the **angle of the mandible**.
3. Measure from the **tip of the nose** to the **tragus of the ear**, plus an additional **1 cm**.

### Standard Adult Sizes
| Size Category | Length | Guedel Number |
| :--- | :--- | :--- |
| **Small Adult** | 80 mm | No. 3 |
| **Medium Adult** | 90 mm | No. 4 |
| **Large Adult** | 100 mm | No. 5 |

*(Note: The above sizing applies to adults; pediatric sizes are correspondingly smaller and must be selected with similar anatomical landmarks)*

### Consequences of Incorrect Sizing
| Sizing Error | Physiological Consequence and Explanation |
| :--- | :--- |
| **Too Small** | The distal tip fails to bypass the tongue and instead pushes the base of the tongue further posteriorly against the pharyngeal wall.<br><ul><li>*Result*: **Worsens** the upper airway obstruction.</li></ul> |
| **Too Large** | The distal tip extends too far down into the hypopharynx, potentially impinging directly on the glottis.<br><ul><li>*Result*: High risk of inducing coughing, gagging, or life-threatening **laryngospasm** if the patient is not deeply anesthetized. Can also mechanically obstruct the glottic opening.</li></ul> |

## Insertion Technique
1. **Ensure Adequate Anesthetic Depth**: The patient must be deeply sedated or anesthetized. Inserting an oral airway in an awake or lightly anesthetized patient with intact laryngeal reflexes will provoke severe gagging, coughing, or laryngospasm.
2. **Clear the Airway**: Ensure the oral cavity is clear of secretions, blood, or foreign debris before insertion.
3. **Placement**: Insertion is best facilitated by opening the mouth and depressing the tongue anteriorly with a tongue blade, allowing the airway to slide easily over the tongue's curvature.
4. **Careful Handling**: Forceful or traumatic insertion must be avoided to prevent damage to the teeth, gums, and delicate oropharyngeal mucosa.

## Disadvantages and Complications
* **Gag Reflex Stimulation**: The device sits in the sensitive posterior pharynx, meaning it cannot be tolerated by conscious patients. 
* **Laryngospasm Trigger**: If placed prematurely during an inhalation induction or left in place too long during emergence as the patient regains reflexes, it can trigger severe, forceful closure of the vocal cords.
* **Trauma**: Inappropriate insertion technique can easily lead to dental chipping, lip lacerations, or pharyngeal bruising.

## Mnemonic for Easy Recall
To remember the key concepts of the Guedel airway, use the mnemonic **ORAL**:
* **O**bstructive relief (*physically prevents tongue fall-back*)
* **R**equires absent reflexes (*deep sedation is mandatory to avoid gagging and laryngospasm*)
* **A**ngle of mouth to angle of mandible (*the standard method for sizing*)
* **L**ip flange and bite block (*key structural features that keep it safe and functional*)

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
