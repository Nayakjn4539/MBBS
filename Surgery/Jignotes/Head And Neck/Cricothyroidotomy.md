---
status: pending
tags: []
subject: Surgery
topic: Head And Neck
up: 106
---
# Cricothyroidotomy

Cricothyroidotomy (also known as cricothyrotomy) is an emergency life-saving procedure performed to establish an airway when [[endotracheal intubation]] and bag-mask ventilation have failed or are contraindicated. It involves creating an opening through the cricothyroid membrane to access the [[trachea]].

## Indications
The primary indication is a **"Cannot Intubate, Cannot Ventilate" (CICV)** scenario.
*   **Severe [[maxillofacial trauma]]:** Massive midface impaction, bilateral mandibular fractures causing the tongue to fall backward, or severe edema preventing oral access.
*   **Upper airway obstruction:** Due to foreign body, angioedema, infection (e.g., [[Ludwig's angina]]), or tumor.
*   **Failed endotracheal intubation:** Inability to visualize vocal cords or pass a tube due to anatomical difficulties or bleeding.
*   **Cervical spine injuries:** Where neck manipulation for intubation is contraindicated.

## Surgical Anatomy
The key landmark is the **cricothyroid membrane** (cricothyroid ligament).
*   **Location:** It lies anteriorly between the inferior border of the thyroid cartilage and the superior border of the cricoid cartilage.
*   **Palpation:**
    1.  Identify the **thyroid notch** (Adam's apple).
    2.  Slide the finger inferiorly into the depression between the thyroid and cricoid cartilages.
    3.  This depression is the cricothyroid membrane.

> [!warning] Diagram Alert
> Surface anatomy of the neck showing the thyroid cartilage, cricoid cartilage, and the cricothyroid membrane relative to the sternal notch

### Mnemonic for Indications: **CHOKE**
*   **C**annot intubate/ventilate
*   **H**ead and neck trauma (severe)
*   **O**bstruction (upper airway)
*   **K**ids? (Generally **Contraindicated** for surgical cric, use needle)
*   **E**dema (Glottic/Laryngeal)

## Contraindications
*   **Children:** Generally contraindicated in children under 12 years of age (varies by guideline, some say <10 or <8). The cricoid cartilage is the narrowest part of the pediatric airway, and surgical division carries a high risk of **subglottic stenosis**. **Needle cricothyroidotomy** is preferred.
*   **Laryngeal fracture or transection:** Performing the procedure through injured tissue may worsen the damage or fail to secure the airway.
*   **Subglottic pathology:** Stenosis or tumor below the membrane.

## Techniques

There are two primary methods: **Needle Cricothyroidotomy** (temporary) and **Surgical Cricothyroidotomy** (definitive emergency airway).

### 1. Needle Cricothyroidotomy (Transtracheal Ventilation)
This is a temporary measure (lasts 30–45 minutes) that provides oxygenation but poor ventilation (CO2 elimination).

**Procedure:**
1.  **Position:** Place the patient supine with neck extended (unless C-spine injury is suspected).
2.  **Preparation:** Clean the skin; identify landmarks.
3.  **Puncture:** Insert a large-bore cannula (12–14G in adults, 14–18G in children) attached to a syringe partially filled with saline or lidocaine.
4.  **Direction:** Insert in the midline, directing the needle **downwards and backwards** at a 45° angle towards the trachea.
5.  **Confirmation:** Aspiration of air bubbles into the fluid-filled syringe confirms tracheal entry.
6.  **Securement:** Advance the catheter (sheath) over the needle into the trachea; withdraw the needle. hold carefully.
7.  **Ventilation:** Connect to a high-pressure oxygen source (e.g., jet ventilator or Manujet).
    *   **Ratio:** 1 second insufflation to 4 seconds exhalation (1:4) to allow passive expiration and prevent barotrauma.

### 2. Surgical Cricothyroidotomy
This establishes a definitive airway and allows for better ventilation than the needle method.

**Procedure:**
1.  **Immobilization:** Manual in-line stabilization if trauma is suspected.
2.  **Identification:** Use the **"Laryngeal Handshake"**:
    *   Stabilize the thyroid lamina with the thumb and middle finger.
    *   Use the index finger to palpate down to the cricothyroid membrane.
3.  **Incision:**
    *   Make a transverse incision through the skin and cricothyroid membrane.
    *   Alternatively, a vertical skin incision followed by a transverse membrane incision can be used to avoid venous bleeding.
4.  **Dilation:** Insert the handle of the scalpel or a **Trousseau dilator** (or curved hemostat) into the incision and rotate 90 degrees to open the airway.
5.  **Intubation:** Insert a small endotracheal tube (size 5.0–7.0 mm ID) or a [[tracheostomy]] tube.
6.  **Verification:** Check for chest expansion and auscultate breath sounds. Inflate the cuff.

> [!warning] Diagram Alert
> Step-by-step illustration of surgical cricothyroidotomy: incision, dilation, and tube insertion

## Comparison of Techniques

| Feature | Needle Cricothyroidotomy | Surgical Cricothyroidotomy |
| :--- | :--- | :--- |
| **Airway Type** | Temporary (Oxygenation mainly) | Definitive Emergency Airway |
| **Primary Use** | Children < 12 yrs; Bridge to surgery | Adults; When needle fails |
| **Equipment** | Wide-bore cannula (12-14G), Jet ventilator | Scalpel, Hemostat/Dilator, Tube |
| **Duration** | 30–45 mins (Limit: [[Hypercapnia]]) | Hours to Days (Until formal trach) |
| **Ventilation** | Jet ventilation (requires high pressure) | Standard low-pressure ventilation |
| **Risk** | Barotrauma, catheter kinking | Hemorrhage, stenosis |

## Complications
**Immediate:**
*   **Hemorrhage:** Injury to the thyroid arteries or anterior jugular veins.
*   **Misplacement:** Creation of a false passage (paratracheal), insertion into the esophagus, or mediastinum.
*   **Subcutaneous emphysema:** Air tracking into neck tissues.
*   **[[Pneumothorax]]/Pneumomediastinum:** From barotrauma (especially with jet ventilation) or direct pleural injury.
*   **Esophageal perforation:** Penetration of the posterior tracheal wall.

**Late:**
*   **Subglottic stenosis:** High risk if the tube is left in place for a prolonged period.
*   **Voice change:** Due to inflammation or damage to the cricothyroid muscle or nerves.
*   **Infection:** Local cellulitis or chondritis.

## Post-Procedure Management
*   **Needle:** Must be converted to a surgical airway (surgical cricothyroidotomy or formal tracheostomy) immediately, as CO2 retention occurs rapidly.
*   **Surgical:** Should be converted to a formal **tracheostomy** (usually within 24 to 48 hours) once the patient is stabilized. This reduces the long-term risk of laryngeal stenosis and vocal cord dysfunction.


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
