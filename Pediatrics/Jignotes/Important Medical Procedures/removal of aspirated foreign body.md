---
status: pending
tags: []
subject: Pediatrics
topic: Important Medical Procedures
up: 566
---

### Removal of Aspirated Foreign Body

**[[Foreign body aspiration, Tracheostomy and Hoarseness#Foreign Body Aspiration|Foreign body aspiration]]** is a common and potentially life-threatening medical emergency, predominantly occurring in young children between 1 and 4 years of age. The most frequent site for lodgment is the **right main bronchus** due to its wider, shorter, and more vertical anatomical structure.

#### Clinical Presentation and Assessment
Prompt recognition is essential as the presentation dictates the immediate sequence of management. Symptoms typically begin with a sudden choking episode followed by a symptom-free interval, which can lead to a delayed diagnosis if the initial event was unwitnessed. 

*   **Mild Obstruction:** The child is able to breathe, vocalize, and cough effectively. Symptoms may include a localized **monophonic wheeze**, coughing, and mild **[[stridor]]**. 
*   **Severe Obstruction:** Indicated by the universal choking sign (clutching the neck), weak or absent cough, inability to speak or cry, marked **[[Respiratory distress syndrome\|respiratory distress]]**, and **[[Cyanosis in newborn|cyanosis]]**. 

**Mnemonic for Severe Obstruction Signs:** **CATS**
*   **C**yanosis
*   **A**bsent or weak cough / inability to vocalize
*   **T**hroat clutching (universal choking sign)
*   **S**tridor (prominent inspiratory noise)

#### Emergency Management (Acute Choking)
The primary goal in the acute setting is to relieve severe airway obstruction. Intervention varies strictly by the age and consciousness level of the patient.

> [!warning] Diagram Alert
> Algorithm flowchart detailing the step-by-step management of a choking infant versus a choking child, including steps for unconscious patients

| Patient Status | Age / Group | Intervention Strategy |
| :--- | :--- | :--- |
| **Conscious, Effective Cough** | All ages | Encourage coughing. Observe closely. **Do not** intervene physically as it may worsen the obstruction. |
| **Conscious, Severe Obstruction** | **Infants** (< 1 year) | 1. Place infant face down over the rescuer's arm/thigh, head lower than the trunk.<br>2. Deliver 5 rapid **back blows** between the scapulae using the heel of the hand.<br>3. Roll infant over and deliver 5 rapid **[[chest compressions]]** (chest thrusts).<br>4. Repeat sequence until object is expelled or infant loses consciousness. *(Note: **Abdominal thrusts** are contraindicated due to the high risk of abdominal organ injury).* |
| **Conscious, Severe Obstruction** | **Children** (> 1 year) | Perform 5 **abdominal thrusts** (**Heimlich maneuver**) standing behind the patient. Repeat until the object is expelled or the child becomes unconscious. |

#### Management of the Unconscious Patient
If the child loses consciousness during attempted removal, the protocol shifts immediately to basic life support and airway visualization:
1.  Carefully place the child supine on a firm surface.
2.  Open the airway using the **head-tilt chin-lift maneuver** or **jaw thrust** (if cervical spine injury is suspected).
3.  Visualize the oropharynx. If the **foreign body** is clearly visible, carefully remove it using a **Magill forceps** or a large forceps.
4.  **Absolute Contraindication:** *Never* perform a **blind finger sweep**, as this can push the object further into the airway and completely occlude the **subglottic region**.
5.  If the object is not visible or cannot be removed, immediately initiate **[[cardiopulmonary resuscitation]]** (CPR), starting with chest compressions. Check the airway before giving rescue breaths.

#### Definitive Hospital Management
Children who present with a history of aspiration but mild or resolved symptoms, or those who require definitive extraction after stabilization, must be managed in a hospital setting.
*   **Diagnostic Imaging:** A **chest X-ray** may show localized hyperinflation (due to a ball-valve effect causing air trapping), atelectasis, or pneumonic infiltrates. However, a normal radiograph does not rule out aspiration.
*   **Surgical Extraction:** **[[Bronchoscopy#Rigid Bronchoscopy|Rigid bronchoscopy]]** under general anesthesia is the gold standard for both diagnosis and therapeutic removal of the object. 
*   **Post-Removal Care:** Includes pulmonary lavage, **chest physiotherapy** to clear secretions, and **antibiotics** if a secondary bacterial infection (such as staphylococcal pneumonia) has developed around the foreign body.

#### Complications of Removal Procedures
Incorrect or forceful maneuvers during resuscitation can lead to iatrogenic injuries.
*   **Chest Compressions / Thrusts:** Can result in **[[Thoracic injury#Rib Fractures|rib fractures]]** and **cardiac damage** (especially in infants).
*   **Abdominal Thrusts (Heimlich):** Misplacement of force can cause **pneumomediastinum**, **[[Spleenic artery aneurysm, infarct and rupture#Splenic Rupture|splenic rupture]]**, **stomach rupture**, and even **aortic injury**.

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
