---
status: pending
tags: []
subject: Obstetrics
topic: Injuries To The Birth Canal
up: 208
---

# Puerperal Hematomas

Puerperal hematomas (also known as pelvic hematomas or vulvovaginal hematomas) refer to the collection of blood within the connective tissues of the pelvis, [[vagina]], or [[vulva]] following childbirth. They occur as a complication of birth canal injuries or blood vessel rupture during the intrapartum or immediate postpartum period. 

#### Etiology and Risk Factors
The development of a puerperal hematoma is primarily due to trauma to the highly vascular maternal tissues during delivery. 

*   **Obstetric Trauma:**
    *   [[Episiotomy]] (especially if improperly repaired or if hemostasis is not secured).
    *   Perineal lacerations and [[Cervical and Vaginal Tears#Vaginal Tears|vaginal tears]].
    *   [[Operative vaginal delivery]] (use of obstetric forceps or vacuum extractor).
*   **Vessel Rupture:** Spontaneous rupture of a blood vessel without any associated surface lacerations.
*   **Underlying Coagulopathies:**
    *   *Acquired:* Consumptive coagulopathy (often secondary to placental abruption or [[acute fatty liver of pregnancy]]).
    *   *Congenital:* Inherited bleeding disorders such as [[von Willebrand disease]].

*Mnemonic to remember risk factors for Puerperal Hematomas:* **FORCE**
*   **F**orceps / Vacuum (Operative delivery)
*   **O**verstretching (Rupture of unlacerated vessels)
*   **R**epair defects / Lacerations
*   **C**oagulopathies
*   **E**pisiotomy

#### Anatomical Classification
Depending on the specific tissue space where the bleeding occurs, hematomas can have several anatomical manifestations:
1.  **Vulvar hematoma:** Bleeding confined to the anterior perineal triangle and structures of the vulva.
2.  **Vaginal hematoma:** Blood collects in the paravaginal connective tissues.
3.  **Ischioanal fossa hematoma:** Collection of blood lateral to the anal sphincter and rectum.
4.  **Supralevator hematoma:** Dangerous collection of blood above the levator ani muscle extending into the broad ligament or retroperitoneal space. 

> [!warning] Diagram Alert
> Coronal and perineal views showing the anatomical locations of puerperal hematomas including supralevator, ischioanal fossa, and vulvar hematomas

#### Clinical Features and Diagnosis
*   **Presentation Timing:** Hematomas can be quickly apparent immediately after delivery or may have a delayed presentation.
*   **Symptoms:**
    *   Severe, agonizing perineal pain or rectal pain (often disproportionate to the visible injury).
    *   Feeling of fullness, pressure, or a strong urge to defecate.
    *   Difficulty in voiding or [[urinary retention]] due to pressure on the [[urethra]].
*   **Signs:**
    *   Visible, tense, fluctuant, and extremely tender swelling in the vulvovaginal region.
    *   Discoloration (bluish or purplish) of the overlying skin or mucosa.
    *   Signs of [[hypovolemic shock]] (tachycardia, hypotension, tachypnea, restlessness, and oliguria), especially if the bleeding is concealed (e.g., supralevator hematoma).
*   **Investigations:**
    *   Pelvic ultrasound can be used to identify the exact location and measure the size of the hematoma.
    *   Complete blood count and coagulation profile to assess blood loss and rule out disseminated intravascular coagulation.

#### Management Principles
The management approach depends strictly on the size of the hematoma, its rate of expansion, and the patient's hemodynamic status.

| Management Approach | Indications | Interventions |
| :--- | :--- | :--- |
| **Conservative Management** | Small hematomas (size < 5 cm); Non-expanding; Hemodynamically stable patient | Application of cold compresses (ice packs) to limit swelling and prevent further bleeding; Administration of [[Teratology and prescribing in pregnancy#Analgesics\|analgesics]] (e.g., NSAIDs); Close observation of vital signs and hematoma size. |
| **Surgical Management** | Large hematomas (size > 5 cm); Expanding hematoma; Severe unremitting pain; Hemodynamic instability | Exploration in the operating theater under general anesthesia; Immediate [[Burns#Fluid Resuscitation\|fluid resuscitation]] and [[Cross Matching and Principles of Blood Transfusion\|blood transfusion]]; Incision and drainage. |

**Steps of Surgical Management:**
1.  **Resuscitation:** Secure wide-bore intravenous access, infuse crystalloids, and prepare cross-matched whole blood or packed red blood cells. 
2.  **Anesthesia & Exposure:** Shift the patient to the operating theater and administer general anesthesia or regional block.
3.  **Incision & Evacuation:** Incise the most prominent part of the mass. The blood clots must be completely scooped out and the cavity irrigated.
4.  **Hemostasis:** Locate and actively ligate the bleeding points. Often, a generalized oozing surface is present rather than a single bleeding vessel.
5.  **Obliteration of Dead Space:** The cavity's dead space must be meticulously obliterated using deep mattress sutures to prevent re-accumulation of blood.
6.  **Drainage:** A closed suction drain may be left in the space for 24 hours.
7.  **Catheterization:** A Foley catheter is inserted to relieve urinary retention and kept in place until local tissue edema subsides (usually 3-5 days).
8.  **Infection Prophylaxis:** Administration of broad-spectrum antibiotics (like third-generation cephalosporins) is mandatory as the hematoma cavity is highly prone to infection.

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
