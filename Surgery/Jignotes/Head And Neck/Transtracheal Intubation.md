---
status: pending
tags: []
subject: Surgery
topic: Head And Neck
up: 105
---

# Transtracheal Intubation (Needle Cricothyroidotomy)

### Overview
Transtracheal intubation, also commonly referred to as **Needle Cricothyroidotomy** or **Transtracheal Jet Ventilation**, is an emergency, life-saving procedure used to secure a temporary airway. It is typically the final step in the "Can't Intubate, Can't Oxygenate" (CICO) algorithm when other non-invasive methods (facemask, supraglottic devices) and endotracheal intubation have failed.

### Indications
This procedure is indicated when an acute upper airway obstruction cannot be relieved by standard methods. Common scenarios include:
*   **"Can't Intubate, Can't Oxygenate" (CICO):** Failure of endotracheal intubation and bag-mask ventilation.
*   **Maxillofacial Trauma:** Severe injuries to the midface or mandible preventing oral access.
*   **Laryngeal Edema:** Anaphylaxis or inhalation burns causing swelling of the glottis.
*   **Trismus:** Inability to open the mouth due to tetanus or local infection (e.g., [[Ludwig's angina]]).
*   **Cervical Spine Injury:** Where neck extension required for intubation is contraindicated.
*   **Impacted Foreign Body:** Obstruction at the level of the vocal cords or above.

### Surgical Anatomy
The procedure targets the cricothyroid membrane, a relatively avascular connective tissue structure.
*   **Location:** Palpable as a depression in the midline of the neck.
*   **Superior Border:** The lower border of the thyroid cartilage (Adam's apple).
*   **Inferior Border:** The upper border of the cricoid cartilage.
*   **Lateral Borders:** Cricothyroid muscles.

> [!warning] Diagram Alert
> sagittal view of the neck showing the thyroid cartilage, cricoid cartilage, cricothyroid membrane, and the angle of needle insertion

### Equipment Required
In an emergency setting, a pre-packaged kit is ideal, but the following can be assembled:
*   **Cannula:** Large-bore plastic sheathed intravascular cannula (14-gauge or 16-gauge).
*   **Syringe:** 10 mL syringe, partially filled with saline or lidocaine.
*   **Oxygen Source:** High-pressure oxygen supply with a flow meter.
*   **Connection Tubing:** Y-connector or specialized jet ventilation tubing (e.g., Manujet).

### Procedure Technique
The technique relies on tactile identification of landmarks and careful insertion to avoid posterior tracheal wall injury.

1.  **Positioning:** Place the patient supine with the neck extended (place a sandbag under the shoulders) to make the landmarks prominent. *Note: Avoid extension if cervical spine fracture is suspected.*
2.  **Identification:** Stabilize the trachea with the non-dominant hand. Use the "Laryngeal Handshake" to identify the thyroid and cricoid cartilages.
3.  **Anesthesia:** If time and patient consciousness allow, infiltrate local anesthetic (lidocaine) over the membrane. In desperate unconscious cases, this is omitted.
4.  **Insertion:**
    *   Attach the 14G/16G needle to the syringe containing fluid.
    *   Puncture the skin in the midline over the cricothyroid membrane.
    *   Direct the needle **downwards and backwards** (caudally) at an angle of approximately **45 degrees** to the skin.
5.  **Confirmation:** Apply negative pressure to the syringe while advancing. The entry into the tracheal lumen is confirmed by the aspiration of **air bubbles** through the fluid (bubbling in the syringe).
6.  **Placement:** Advance the plastic cannula over the needle into the trachea and withdraw the metal needle. **Carefully hold and fix** the cannula; do not let go, as it can easily dislodge into subcutaneous tissues.
7.  **Ventilation:** Connect the cannula to a high-pressure oxygen source.

### Jet Ventilation Protocol
Because the cannula diameter is small, standard low-pressure ventilation is ineffective. **Transtracheal Jet Ventilation** is required:
*   **Inflow (Inspiration):** Connect to high-pressure O2 (approx 4 bar/50 psi or wall oxygen at 15L/min). Deliver oxygen for **1 second**.
*   **Outflow (Expiration):** Allow passive expiration for **4 seconds** (ratio of 1:4).
*   **Mechanism:** Inspiration is active (jetting); Expiration is passive (lung recoil).
*   **Crucial Caveat:** Expiration must occur through the patient's native upper airway (glottis/mouth). If the upper airway is completely obstructed (closed glottis), air trapping occurs, leading to barotrauma.

### Limitations
*   **Time Limit:** This is a **temporary measure**. It provides oxygenation but is poor at removing Carbon Dioxide (CO2). It generally allows ventilation for 30–45 minutes (though some sources suggest up to 1 hour or more) to buy time for a definitive airway.
*   **CO2 Retention:** Progressive [[hypercapnia]] and respiratory acidosis will develop.
*   **Definitive Airway:** Must be followed by [[endotracheal intubation]] (retrograde or fiberoptic) or a surgical [[tracheostomy]]/[[cricothyroidotomy]].

### Complications
| Complication | Cause/Mechanism |
| :--- | :--- |
| **Surgical Emphysema** | Dislodgement of the cannula into subcutaneous tissue; air is pumped into the neck/chest wall. |
| **Barotrauma** | High pressure buildup if exhalation is blocked (closed glottis) or improper I:E ratio. Can lead to [[pneumothorax]]. |
| **Esophageal Perforation** | Needle inserted too deeply, piercing the posterior tracheal wall. |
| **Bleeding/Hematoma** | Injury to thyroid vessels or cricothyroid artery. |
| **Hypercapnia** | Inadequate exhalation of CO2 through the narrow catheter. |
| **Catheter Kinking** | Plastic cannulas are prone to kinking, obstructing flow. |

### Mnemonics
To remember complications of airway tubes/ventilation: **DOPE**
*   **D** - Dislodgement (tube/cannula moves out)
*   **O** - Obstruction (secretions, kinking)
*   **P** - Pneumothorax (barotrauma)
*   **E** - Equipment failure (oxygen source disconnect)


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
