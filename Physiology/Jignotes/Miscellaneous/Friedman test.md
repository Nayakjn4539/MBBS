---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1550
---

### Friedman Test

**Overview**
The Friedman test is a historical biological test used for the confirmation of pregnancy. It relies on the detection of [[human chorionic gonadotropin]] (hCG) in the maternal urine, utilizing a live animal model to observe physiological responses to the hormone. 

**Principle**
During early pregnancy, the syncytiotrophoblast of the placenta secretes high levels of hCG, which is subsequently excreted in the urine. Because hCG possesses strong luteinizing activity, injecting it into a female animal induces rapid ovulatory changes. By utilizing a virgin female rabbit, the test ensures that any observed ovulatory changes are strictly due to the injected hCG and not a prior mating event.

**Procedure**
*   **Specimen Collection:** A morning urine sample is collected from a woman with a doubtful pregnancy, typically around the 60th to 70th day of [[amenorrhea]].
*   **Animal Subject:** A virgin female rabbit is isolated for the test.
*   **Inoculation:** 3 to 5 ml of the collected urine is injected into the peritoneal cavity (or intravenously) of the rabbit.
*   **Incubation Time:** The animal is observed for a period of **2 days**.

> [!warning] Diagram Alert
> Flowchart showing the steps of the Friedman test from maternal urine collection to the observation of the rabbit's ovaries

**Observation and Interpretation**
*   **Positive Test:** The presence of hCG in the urine causes visible ovulatory changes (such as hemorrhagic or luteinized follicles) in the ovary of the rabbit within 48 hours, confirming pregnancy. 
*   **Negative Test:** No ovulatory or luteinizing changes are observed in the ovary.

### Comparison of Historical Biological Pregnancy Tests

For context, the Friedman test was one of several biological assays used before modern diagnostics were developed. 

| Test Name | Animal Used | Time Required | Positive Response |
| :--- | :--- | :--- | :--- |
| **Friedman test** | Virgin female rabbit | 2 days | Ovulatory changes in the ovary |
| **[[Aschheim-Zondek test]]** | Immature female mice | 5 days | Presence of hemorrhagic and luteinized follicles |
| **[[Galli-Mainini test]]** | Male frog (*Rana*) | 3 hours | Release of spermatozoa into the animal's urine |

**Clinical Significance and Current Status**
*   **Obsolete Status:** The Friedman test and other in vivo biological tests are **not done nowadays**. 
*   **Modern Alternatives:** They have been entirely replaced by highly sensitive, rapid, and animal-free diagnostic methods such as immunological tests (e.g., latex agglutination) and [[enzyme-linked immunosorbent assay]] (ELISA) which can detect minute quantities of hCG at much earlier stages of pregnancy.

**Mnemonic**
To remember the specific animal model and test name:
**F**riedman test uses a **F**emale **R**abbit.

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
