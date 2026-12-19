---
status: pending
tags: []
subject:
topic:
up: 204.2
Date: 2026-04-29
Time: 08:45
video link:
---
# Metal Fume Fever

**Synonyms**
*   Metal fume fever is also known as smelter’s shakes, brass chills, Monday morning fever, or Monday fever.
*   Other common synonyms include brass founder’s ague, brazier disease, copper colic, foundry fever, galvanised shakes, "galvo", metal ague, metal shakes, the shakes, the smothers, welder’s ague, and zinc chills.

**Etiology and At-Risk Occupations**
*   The condition is caused by the inhalation of fumes produced when specific metals are heated above their melting points.
*   The metals involved, in decreasing order of importance, include zinc, copper, magnesium, iron, chromium, cadmium, nickel, manganese, mercury, cobalt, lead, antimony, selenium, beryllium, vanadium, silver, and aluminum.
*   Occupations most commonly affected include welding, galvanizing, smelting, metal refining, electroplating, metal polishing, metallic pigment manufacture, alloy making, ship breaking, and brass foundry operations.

**Clinical Features**
*   The syndrome presents as a flu-like illness.
*   The onset of symptoms typically begins 4 to 8 hours after exposure to the metal fumes.
*   Clinical manifestations include fever, chills, headache, myalgia, cough, dyspnea, fatigue, metallic taste, salivation, thirst, sweating, tachycardia, tachypnea, and cyanosis.
*   Patients may also exhibit reduced pulmonary function tests.
*   The symptoms usually resolve spontaneously within 24 to 36 hours after the cessation of exposure.
*   Workers often recover over the weekend but experience a return of symptoms upon returning to work, giving rise to the term "Monday fever".
*   Residual pulmonary lesions and sequelae are extremely rare and are not considered classical signs of the disease, though specific exposures to chromium and nickel fumes carry an increased risk of lung cancer.

**Diagnosis**
*   A clinical history of occupational exposure to metal fumes makes the diagnosis evident.
*   Laboratory investigations may reveal an elevated white blood cell (WBC) count, indicating leukocytosis.
*   The chest X-ray is typically clear and normal.
*   Heavy metal screens or specific metal assays may be necessary to identify the exact causal agent in patients with significant toxicity.

**Treatment**
*   Management is primarily symptomatic and non-specific, involving the administration of analgesics and antipyretics as necessary.
*   Chelation therapy or specific antidotal therapy may be required depending on the type of toxic metal inhaled.
*   Corticosteroids (such as 60 mg/day of prednisone tapered over a week, or a single IV dose of 250 to 500 mg methylprednisolone) are occasionally recommended to reduce the inflammatory response if serious pulmonary involvement occurs, although definitive controlled studies on their benefits are lacking.
*   Prophylactic antibiotics are generally not recommended unless a concurrent bacterial infection is suspected.

**Prevention**
*   Prevention relies heavily on the implementation of engineering controls in the workplace.
*   Recommended measures include general room ventilation, local exhaust ventilation, process enclosure, down-draft or cross-draft tables, and the use of fume extractors.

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
