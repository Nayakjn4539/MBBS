---
status: pending
tags: []
subject: Obstetrics
topic: Normal Puerperium
up: 94
---

# Management of Ailments in Puerperium

### Management of Minor Ailments in Puerperium

#### 1. After-Pains
- **Definition**: Spasmodic, painful uterine contractions occurring during the early puerperium. 
- **Incidence**: They are more commonly seen in multiparous women due to less sustained uterine tone, and are frequently precipitated during breastfeeding (due to endogenous [[oxytocin]] release causing the uterus to contract).
- **Management**:
  - Reassurance to the mother that these are normal physiological events promoting uterine involution and preventing [[postpartum hemorrhage]].
  - Gentle massage of the uterine fundus to expel blood clots that might be causing distension.
  - **Pharmacotherapy**: Mild analgesics such as NSAIDs (e.g., [[Ibuprofen]]) or [[Paracetamol]] are highly effective and safe during lactation. *(Note: Specific pharmacological treatments for after-pains are drawn from standard medical guidelines outside the provided sources).*

#### 2. Retention of Urine and Bladder Dysfunctions
- **Etiology**: Common in the first few days postpartum due to decreased bladder sensitivity, reflex spasm of the urethral sphincter secondary to perineal trauma/[[episiotomy]], or the lingering effects of [[Anaesthesia for caesarian Section#Regional Anesthesia|regional anesthesia]] (such as spinal anesthesia or epidural analgesia).
- **Management**:
  - Encourage early ambulation to facilitate spontaneous [[micturition]].
  - Provide reassurance, alleviate anxiety, and ensure adequate privacy.
  - **Conservative measures**: Pouring warm water over the [[vulva]], or letting a nearby tap run to psychologically stimulate the micturition reflex.
  - **Catheterization**: If conservative measures fail, use a simple rubber catheter or Foley's catheter to empty the bladder. This prevents bladder overdistension and reduces the risk of secondary urinary tract infection.

#### 3. Bowel Abnormalities ([[Constipation]])
- **Etiology**: Sluggish bowel movements are common due to relaxed abdominal muscles, decreased gastrointestinal motility during labor, and the patient's voluntary withholding of stool due to fear of pain from the episiotomy wound or [[perineal tears]].
- **Management**:
  - **Dietary modifications**: Advise a diet rich in dietary fiber (e.g., fresh fruits, vegetables, whole grains) and adequate fluid intake.
  - Encourage [[Management of Normal Puerperium#Postpartum Exercises|postpartum exercises]] and early ambulation to improve the [[muscle tone]] of the abdominal and pelvic floor muscles.
  - **Pharmacotherapy**: If required, mild [[laxatives]], [[stool softeners]], or a glycerine suppository can be prescribed to ease bowel movements and avoid straining. *(Note: Detailed dietary management of constipation draws on standard medical knowledge outside the provided text).*

#### 4. Perineal Pain and Episiotomy Wound Care
- **Etiology**: Pain, edema, or inflammation at the site of perineal lacerations or episiotomy.
- **Management**:
  - **Local Hygiene**: The [[perineum]] must be kept clean and dry. Regular cleaning with soap and water or an antiseptic solution is recommended.
  - **Analgesia**: Nonsteroidal anti-inflammatory agents (NSAIDs) should be administered orally or as a suppository to alleviate pain. 
  - **Physical therapies**: 
    - Application of infrared heat or dry heat can provide significant pain relief and promote healing.
    - Sitz baths are very soothing for perineal discomfort.
  - **Antibiotics**: Routine prophylactic antibiotics are generally not recommended for an uncomplicated healing episiotomy.

#### 5. Breast Complications ([[Breast feeding problems#Breast Engorgement|Breast Engorgement]] and Cracked Nipples)
- **Clinical Presentation**: The mother may present with breasts that feel "full", heavy, and tender, particularly around the 2nd to 4th postnatal day when mature milk "comes in". Cracked nipples or fissured nipples can cause severe pain during suckling.
- **Management of Engorgement**:
  - Encourage frequent, on-demand breastfeeding to empty the breasts effectively.
  - Ensure proper latching technique and attachment of the baby to the breast.
  - Manual expression of breast milk or use of a breast pump to relieve tension before feeding.
  - Mild [[Teratology and prescribing in pregnancy#Analgesics|analgesics]] to manage pain.
- **Management of Cracked Nipples**:
  - Correct the infant's positioning and latch.
  - Apply expressed hindmilk to the nipples after feeding and let them air dry. *(Note: Specific nipple care protocols draw on standard medical knowledge outside the provided text).*

#### 6. Postpartum Blues (Maternity Blues)
- **Clinical Presentation**: Transient emotional lability characterized by mood swings, tearfulness, anxiety, and mild depressive symptoms. It affects a significant proportion of women in the first week postpartum.
- **Management**:
  - Provide continuous emotional support, reassurance, and sympathetic handling.
  - Inform the mother and family that this is a temporary and highly common condition, often driven by sudden hormonal shifts, physical stress, and fatigue.
  - Ensure the mother gets adequate rest and sleep.
  - Monitor for progression into more severe postpartum depression or postpartum psychosis, which would require formal psychiatric evaluation.

#### 7. Mild [[Puerperal Pyrexia]]
- **Definition**: A rise in temperature during the puerperium. While severe causes like [[puerperal sepsis]] must be ruled out, minor ailments can also cause mild fever.
- **Common Etiologies**: Breast engorgement (breast fever), mild urinary tract infection, or minor wound infection.
- **Management**:
  - Investigate the source: Systematically check pulse, temperature, uterine involution (fundal height), [[lochia]] for foul odor, breasts for mastitis, and the perineum for wound breakdown.
  - Treat the underlying cause (e.g., antipyretics for fever, adequate hydration, and appropriate antibiotic therapy if a specific bacterial infection is identified).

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
