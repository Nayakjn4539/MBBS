---
status: pending
tags: []
subject: Obstetrics
topic: Current Topics In Obstetrics
up: 298
---

# Antibiotic prophylaxis in Cesarean Section

### Principles of Antibiotic Prophylaxis in [[Cesarean Section]]

Cesarean Section is a major abdominal surgery that carries a risk of infectious complications such as postcesarean metritis, wound infection, and [[puerperal sepsis]]. The administration of prophylactic antibiotics is a mandatory step in optimizing maternal outcomes and minimizing these morbidities.

#### Choice of Antimicrobial Agents
The selection of the appropriate intravenous antibiotics relies on covering the polymicrobial flora commonly ascending from the female genital tract during the procedure.

| Patient Profile | Recommended Prophylaxis | Key Notes |
| :--- | :--- | :--- |
| **Standard / Uncomplicated** | [[Ampicillin]] (2 g IV) OR Cefazolin (1 g IV) | A first-generation cephalosporin or Ampicillin is the ideal standard of care. |
| **High Risk for Metritis** | Standard agent + [[Azithromycin]] | This extended-spectrum prophylaxis has been shown to further reduce the rates of postcesarean metritis. |
| **Known [[Staphylococcal infections\|MRSA]] Carrier** | Standard agent + [[Vancomycin]] | Tailored for women known to be colonized with methicillin-resistant Staphylococcus aureus. |

#### Timing of Administration
The protocol regarding the exact timing of the infusion has undergone a paradigm shift based on clinical evidence:
*   **Traditional Approach:** Historically, the antibiotic was administered intravenously *after* the umbilical cord was clamped and cut. The rationale was to minimize the [[Human Chorionic Gonadotropin|fetus]]'s exposure to the drug.
*   **Current Evidence-Based Approach:** Modern data and guidelines from the American College of Obstetricians and Gynecologists (ACOG) conclude that evidence strongly favors predelivery administration. Giving the drug before the skin incision significantly lowers maternal infection rates compared to post-cord clamping administration. 

> [!warning] Diagram Alert
> flowchart showing the sequence of preoperative preparation, ideal timing of predelivery antibiotic administration, skin incision, and delivery of the fetus

#### Dosing and Duration
*   **Single Dose Efficacy:** A single-dose prophylaxis is considered ideal. Research demonstrates that a single dose is just as effective as using broad-spectrum agents or a multiple-dose regimen. No additional benefit has been proven for administering multiple doses prophylactically.
*   **Transitioning to Therapeutic Use:** If the woman develops clinical signs of an active infection postoperatively (e.g., [[fever]], urinary tract infection, or sepsis), the prophylactic protocol is abandoned, and therapeutic antibiotics must be administered and continued until the patient remains fever-free for at least 48 hours.

#### Adjunctive Preventive Measures
Beyond systemic administration, local site preparations can provide additive protective effects:
*   Performing preoperative vaginal cleansing has been shown to yield additive salutary effects in reducing infectious morbidity.
*   This is typically achieved through the use of a povidone-iodine rinse or the direct application of metronidazole gel to the vaginal canal before the surgery begins.

#### Special Considerations: Heart Disease
*   **[[Infective Endocarditis]]:** Routine antibiotic prophylaxis against infective endocarditis is not recommended for most pregnant women with underlying cardiac conditions. 
*   **Exceptions:** Strict exceptions to this rule include women with [[cyanotic heart disease]], those with prosthetic valves, or both. 
*   **Drug Overlap:** Fortunately, the standard antibiotic regimens selected for routine Cesarean Section infection prophylaxis also serve adequately for endocarditis prophylaxis when it is specifically indicated.

### Mnemonic for Cesarean Prophylaxis
Remember the acronym **SAVE** to recall the optimal strategies for preventing surgical infections during a Cesarean Section:
*   **S**ingle dose is sufficient (no multiple-dose regimen needed).
*   **A**mpicillin or Cefazolin are the standard drugs of choice.
*   **V**aginal cleansing (iodine/metronidazole) acts as a powerful adjunct.
*   **E**arly administration (predelivery/before skin incision) is favored over waiting for cord clamping.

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
