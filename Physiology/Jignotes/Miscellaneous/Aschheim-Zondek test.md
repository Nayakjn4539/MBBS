---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1549
---

### Aschheim-Zondek Test

**Overview**
* The Aschheim-Zondek test is a historical biological test used for the confirmation of pregnancy.
* **Current Status:** This test is **not done nowadays**, having been rendered obsolete by faster, highly sensitive modern immunological and radio-immunological tests (e.g., [[Enzyme-Linked Immunosorbent Assay|ELISA]], [[radioimmunoassay]]).
* **Physiological Basis:** The test relies on the luteinizing activity of [[Human Chorionic Gonadotropin]] (HCG). HCG is secreted by the syncytiotrophoblast during early pregnancy. When urine containing HCG is injected into an animal, it mimics the effects of [[luteinizing hormone]] and induces visible ovulatory and gonadal changes.

**Procedure**
1. **Sample Collection:** A morning urine sample is collected from the mother around the 60th to 70th day of [[amenorrhea]] (when HCG levels normally peak).
2. **Injection:** 3 to 5 ml of the collected urine is injected directly into the peritoneal cavity of the test animal. For the Aschheim-Zondek test specifically, the required animal model is **immature female mice**.
3. **Incubation:** The physician must wait for a duration of **5 days** to allow the hormones to take effect on the animal's reproductive organs.

**Interpretation of Results**
* **Positive Pregnancy Test:** The test is deemed positive if examination of the immature female mice reveals the presence of **hemorrhagic follicles** and **luteinized follicles** in the ovaries. 

> [!warning] Diagram Alert
> Flowchart illustrating the steps of the Aschheim-Zondek test from human urine collection to the final observation of hemorrhagic and luteinized follicles in the ovaries of the immature female mouse

### Comparison with Other Historical Biological Pregnancy Tests

While the Aschheim-Zondek test utilized mice, other in-vivo biological tests capitalized on the same physiological principle using different animals and observation times.

| Test Name | Animal Model | Time Required | Positive Response |
| :--- | :--- | :--- | :--- |
| **Aschheim-Zondek test** | Immature female mice | 5 days | Presence of hemorrhagic follicles and luteinized follicles |
| **[[Friedman test]]** | Virgin female rabbit | 2 days | Ovulatory changes in the ovary |
| **[[Galli-Mainini test]]** | Male frog (*Rana*) | 3 hours | Presence of spermatozoa in the frog's urine (infused HCG causes release of spermatozoa in male animals) |

*(Note: In the Galli-Mainini test, the urine is typically injected into the dorsal lymph sac of the frog rather than the peritoneal cavity).*

> **Mnemonic to remember Biological Pregnancy Tests & their Animals:**
> **A**ll **M**ice **F**ind **R**abbits **G**reat **F**rogs
> * **A**schheim-Zondek = **M**ice
> * **F**riedman = **R**abbits
> * **G**alli-Mainini = **F**rogs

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
