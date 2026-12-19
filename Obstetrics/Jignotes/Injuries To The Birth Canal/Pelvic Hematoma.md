---
status: pending
tags: []
subject: Obstetrics
topic: Injuries To The Birth Canal
up: 205
---

# Pelvic Hematoma

Pelvic hematoma (or puerperal hematoma) refers to a collection of blood in the connective tissues of the pelvis, vagina, or vulva following childbirth. It is a significant complication among injuries to the birth canal and can present with hidden or obvious blood loss.

#### **Etiology and Risk Factors**
The formation of a pelvic hematoma typically occurs due to trauma to the vascular structures during the birthing process. 
*   **Direct Trauma:** Most often associated with a vaginal laceration, [[episiotomy]], or an [[operative vaginal delivery]] (such as [[forceps delivery]] or [[vacuum extraction]]).
*   **Spontaneous Vessel Rupture:** May develop following the rupture of a blood vessel in the pelvic region without any associated visible lacerations on the mucosal or skin surface.
*   **Underlying Coagulopathy:** Faulty clotting mechanisms can predispose a woman to hematoma formation. This may be acquired (e.g., consumptive coagulopathy resulting from placental abruption or [[acute fatty liver of pregnancy]]) or congenital (e.g., [[von Willebrand disease]]).

#### **Classification of Pelvic Hematomas**
Hematomas in the pelvic region are anatomically classified based on their relationship to the levator ani muscle (the pelvic diaphragm):

1.  **Infralevator Hematoma:** Located below the pelvic diaphragm.
    *   **Vulvar hematoma:** Blood collects in the subcutaneous tissue of the vulva.
    *   **Anterior perineal triangle hematoma**.
    *   **Ischioanal fossa hematoma**.
2.  **Supralevator Hematoma:** Located above the pelvic diaphragm.
    *   **Broad ligament hematoma:** Blood collects in the retroperitoneal space within the leaves of the broad ligament.

> [!warning] Diagram Alert
> schematic cross-section of the female pelvis showing the levator ani muscle and the locations of infralevator and supralevator hematomas

#### **Clinical Features and Diagnosis**
The clinical presentation depends heavily on the location and size of the hematoma. Symptoms may be quickly apparent, or the hemorrhage may be delayed.

*   **Pain:** Women often complain of severe perineal pain or intense pelvic pain that is out of proportion to the expected postpartum discomfort.
*   **Urinary Symptoms:** A common presentation is the inability to void or [[urinary retention]] due to the mass compressing the [[urethra]] or [[urinary bladder]].
*   **Palpable Mass:** A tense, tender, and fluctuant swelling may be visible on the vulva or felt within the vaginal walls.
*   **Concealed Hemorrhage:** If the hematoma is located above the pelvic diaphragm (supralevator), it may not be visible externally and might only be diagnosed by a careful [[diagnosis of Breech Presentation#Vaginal Examination|vaginal examination]]. 
*   **Signs of Shock:** Expanding large hematomas can sequester massive amounts of blood, leading to hemodynamic instability and signs of [[hypovolemic shock]] (e.g., [[tachycardia]], [[Postural Hypotension|hypotension]]).
*   **Imaging:** An ultrasound examination can be highly informative to reveal the exact location and extent of the hematoma.

#### **Management of Pelvic Hematoma**
The management strategy is dictated by the size of the hematoma, the rate of expansion, and the hemodynamic status of the patient. Simultaneous resuscitative measures (like intravenous fluids and blood transfusion) must be taken if the patient is in shock.

*Mnemonic to remember management indications: **"S-I-Z-E"***
*   **S**mall (<5 cm) = Conservative management
*   **I**ncreasing size = Surgical exploration
*   **Z**ero hemodynamic stability = Resuscitate & Operate
*   **E**xtreme pain = Consider surgical drainage

| Management Approach | Indications | Interventions |
| :--- | :--- | :--- |
| **Conservative Management** | Small hematomas (less than 5 cm); hemodynamically stable patient; no expansion. | - Application of cold compresses or ice packs to limit swelling and prevent further bleeding.<br>- Administration of [[Teratology and prescribing in pregnancy#Analgesics\|analgesics]] for pain relief.<br>- Strict observation of vital signs and hematoma size. |
| **Surgical Management** | Large hematomas (> 5 cm); hemodynamic instability; increasing size of the hematoma; severe external pain. | - Proceed to the operation theater under general anesthesia.<br>- See specific surgical steps below. |

##### **Surgical Steps for Infralevator Hematoma (Vulvovaginal)**
1.  **Incision and Drainage:** An incision is made over the hematoma, and the accumulated blood clots are scooped out and completely evacuated.
2.  **Hemostasis:** Bleeding points, if visible, are secured and ligated. Often, a generalized oozing surface is seen without a definite single bleeder.
3.  **Obliteration of Dead Space:** The cavity of the hematoma is closed and the dead space is obliterated using deep mattress sutures. 
4.  **Drainage and Catheterization:** A closed suction drain may be left in the space for 24 hours. A Foley catheter is inserted and left in place until the local tissue edema subsides.
5.  **Adjuvant Therapy:** Administration of a prophylactic antibiotic is essential to prevent secondary infection.
6.  **Alternative:** Selective angiographic embolization of the bleeding vessel can be used to control hemorrhage in cases of intractable hematomas.

##### **Surgical Steps for Supralevator Hematoma (Broad Ligament Hematoma)**
1.  **Abdominal Approach:** Management requires a [[Septic Abortion#Laparotomy|laparotomy]].
2.  **Evacuation:** The anterior leaf of the broad ligament peritoneum is incised, and the blood clot is scooped out.
3.  **Vessel Ligation:** Bleeding points are identified, secured, and ligated. 
4.  **Caution:** Random blind sutures must be strictly avoided in this area to prevent inadvertent ureteric damage.
5.  **Advanced Hemostasis:** If the oozing continues and cannot be controlled locally, the surgeon may have to tie the anterior division of the internal iliac artery.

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
