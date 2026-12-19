---
status: pending
tags: []
subject: Obstetrics
topic: Antenatal Care, Preconceptional Counseling And Care
up: 71
---
# Minor Ailments During Pregnancy
### Nausea and Vomiting (Morning Sickness)
Nausea and vomiting, commonly known as morning sickness, are highly prevalent minor ailments during the first trimester of pregnancy. While considered physiological, they can be exaggerated in conditions like multiple pregnancy or molar pregnancy. When vomiting becomes severe and intractable, it is termed [[hyperemesis gravidarum]].
**Management:**
*   **Dietary Changes:** 
    *   Advise the patient to consume dry toast or biscuits upon waking up.
    *   Take frequent, small, protein-rich meals rather than large, heavy meals.
    *   Fatty, spicy, and highly seasoned foods must be avoided.
*   **Behavior Modification:** Identify and avoid personal triggering factors (e.g., strong odors).
*   **Medications:** If symptoms persist and affect the mother's daily routine, antiemetic medications and nutritional support (such as [[vitamin B1]], [[vitamin B6]], [[vitamin C]], and [[Vitamin B12|vitamin B12]]) may be prescribed after confirming the viability of the pregnancy and ruling out other medical/surgical causes.
### Backache
Backache is a common problem affecting approximately 50% of pregnant women. It is primarily driven by biomechanical and hormonal changes.
**Etiological Factors:**
1.  **Hormonal Changes:** Joint and ligament laxity induced by hormones like [[relaxin]] and [[estrogen]].
2.  **Mechanical Factors:** Excessive weight gain, progressive hyperlordosis, and the anterior tilt of the pelvis.
3.  **Lifestyle & Posture:** Faulty posture and the use of high-heeled shoes.
4.  **Associated Conditions:** Muscular spasm, urinary tract infection, or [[constipation]].
**Management:**
*   Avoid excessive weight gain during the pregnancy.
*   Advise adequate rest with the elevation of legs to flex the hips.
*   Correct and improve the daily posture.
*   Use a well-fitted pelvic girdle belt to correct the lumbar lordosis during walking.
*   Ensure rest on a hard bed.
*   Symptomatic relief can be achieved by massaging the back muscles and using mild [[Teratology and prescribing in pregnancy#Analgesics|analgesics]] to relieve muscle spasm.
### Vaginal Discharge (Leukorrhea)
Pregnant women commonly develop increased vaginal discharge (leukorrhea). 
**Etiology:**
*   This is predominantly physiological, resulting from increased mucus secretion by the cervical glands in response to hyperestrogenemia (elevated estrogen levels) and pelvic congestion.
**Management:**
*   **Reassurance:** Provide assurance to the patient that this is a normal physiological change.
*   **Hygiene:** Advise the maintenance of strict local cleanliness.
*   **Exclude Pathology:** It is essential to exclude pathological infections. If symptoms like intense pruritus, foul odor, or altered color are present, rule out Trichomonas, [[Candida Albicans|Candida]], or [[bacterial vaginosis]]. If present, treat appropriately with localized applications of [[metronidazole]] or [[miconazole]].
### Pedal Edema
Mild swelling of the legs, specifically [[Minor Ailments During Pregnancy#Pedal Edema|pedal edema]], is frequently observed, especially by the evening. 
**Management & Precautions:**
*   Ensure the [[edema]] subsides after overnight rest.
*   Rule out pathological causes: Pathological edema (present in the morning) or generalized swelling must immediately prompt investigations to exclude [[preeclampsia]] (checking [[blood pressure]] and urine protein).
### Varicose Veins and Hemorrhoids
The tendency for swelling of the legs, [[varicose veins]], and [[hemorrhoids]] is greater in pregnancy, especially exacerbated in cases of multiple pregnancy due to the undue enlargement of the [[uterus]] and increased pressure on pelvic veins.
**Management:**
*   Advise lateral positioning (preferably the left lateral decubitus position) to avoid aortocaval compression.
*   Avoid constipation to prevent straining, which worsens hemorrhoids.

### Palpitations and Breathlessness
Palpitations and shortness of breath (dyspnea) on exertion are common, particularly in the later months of pregnancy. 
**Etiology:** 
*   These symptoms arise due to physiological adaptations in the [[Omega-3 Fatty Acid#Cardiovascular System|cardiovascular system]] (increased [[cardiac output]] and [[Blood Volume Measurement|blood volume]]) and upward pressure on the diaphragm by the growing gravid uterus. 

*(Note: While physiological, severe dyspnea, orthopnea, or hemoptysis are non-physiological and warrant immediate evaluation for underlying [[valvular heart disease]].)*

---
### Summary of Minor Ailments and Management Interventions

| Minor Ailment | Primary Cause | First-Line Management |
| :--- | :--- | :--- |
| **Morning Sickness** | Hormonal changes | Dry toast, small frequent protein-rich meals, trigger avoidance. |
| **Backache** | Relaxin/Estrogen induced laxity, hyperlordosis | Posture correction, pelvic girdle belt, hard bed, leg elevation. |
| **Leukorrhea** | Hyperestrogenemia | Reassurance, local hygiene, rule out vaginal infections. |
| **Pedal Edema** | Venous pooling | Rest, elevate legs; monitor for preeclampsia if persistent. |
| **Varicose Veins / Hemorrhoids** | Pelvic pressure from uterus | Avoid constipation, rest in lateral position. |

---
### Mnemonics for Minor Ailments
**Mnemonic:** **"VAMP B"** (To easily recall the common minor ailments presented during antenatal visits)
*   **V** - Varicose veins & Vaginal discharge
*   **A** - Ankle edema (Pedal edema)
*   **M** - Morning sickness (Nausea & Vomiting)
*   **P** - Palpitations
*   **B** - Backache & Breathlessness

> [!warning] Diagram Alert
> Flowchart showing the algorithmic approach to differentiating physiological minor ailments from pathological symptoms during an antenatal visit, including triggers for referral (e.g., differentiating physiological pedal edema from preeclampsia).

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
