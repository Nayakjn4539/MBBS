---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1551
---

# Galli-Mainini Test

The Galli-Mainini test is a historical biological assay utilized to detect pregnancy by demonstrating the presence of [[Human Chorionic Gonadotropin]] (hCG) in a patient's urine. Because of the advent of highly sensitive immunological methods (like [[Enzyme-Linked Immunosorbent Assay|ELISA]] and [[Radioimmunoassay]]), this test is **not done nowadays**.

### Principle
The test relies on the biological effects of hCG on animal gonads. hCG possesses potent luteinizing activity. When urine containing high levels of hCG is injected into a male animal, this luteinizing action triggers the rapid release of spermatozoa.

### Procedure 
*   **Specimen Collection:** A morning urine sample is collected from a woman suspected of being pregnant, typically around the **60th to 70th day of [[amenorrhea]]**.
*   **Animal Subject:** The test exclusively utilizes a **male frog** (specifically of the genus *Rana*).
*   **Inoculation:** 3 to 5 ml of the collected urine is injected directly into the **dorsal lymph sac** of the frog.
*   **Observation Period:** The animal is observed, and its urine is checked after exactly **3 hours**.

> [!warning] Diagram Alert
> Flowchart of the Galli-Mainini test procedure showing the injection of maternal urine into the dorsal lymph sac of a male frog and the subsequent microscopic observation of frog urine for spermatozoa

### Result Interpretation
*   **Positive Test (indicates pregnancy):** The presence of spermatozoa in the frog's urine after 3 hours, indicating that the hCG in the injected human urine successfully stimulated the frog's gonads.
*   **Negative Test:** No spermatozoa are found in the frog's urine. 

---

### Comparison with Other Historical Biological Pregnancy Tests
While the Galli-Mainini test utilized male frogs, other contemporary biological tests utilized female animals to detect ovulatory changes or luteinization caused by hCG.

| Test Name | Animal Subject | Incubation Time | Positive Response |
| :--- | :--- | :--- | :--- |
| **Galli-Mainini test** | Male frog (*Rana*) | 3 hours | Spermatozoa present in frog's urine |
| **[[Aschheim-Zondek test]]** | Immature female mice | 5 days | Presence of hemorrhagic and luteinized follicles |
| **[[Friedman test]]** | Virgin female rabbit | 2 days | Ovulatory changes in the ovary |

**💡 Mnemonic for Biological Tests:**
*   **G**alli-**M**ainini = **G**uys (Male frogs) **M**ake sperm in 3 hours!
*   **F**riedman = **F**ast female rabbits (2 days).
*   **A-Z** = **A**ll the way to **5 days** (Mice).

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
