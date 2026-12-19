---
status: pending
tags:
  - incomplete
subject: Forensic Medicine
topic: Forensic Psychiatry
up: 180
---

# Impulse

### Definition
Impulse is a sudden and **irresistible force** compelling a person to the conscious performance of some action without motive or forethought. The individual retains the knowledge that the act is wrong, but is unable to resist the urge to perform it due to a failure of will/volition.

### Phases of Impulse
The psychological cycle of an impulse typically follows three stages:
1.  **Prodromal Phase:** A feeling of rising tension, anxiety, or restlessness before the act.
2.  **Execution Phase:** The sudden performance of the act.
3.  **Relief Phase:** A sense of gratification, relief, or release of tension immediately following the act. Guilt or regret may follow later.

### Characteristics of Impulsive Acts
*   **Sudden onset:** Occurs without warning.
*   **No Motive:** The act is purposeless in the criminal sense (e.g., stealing not for gain, but for the thrill).
*   **No Forethought/Planning:** There is no preparation or premeditation.
*   **No Accomplices:** Usually committed alone.
*   **No Attempt to Conceal:** The person does not try to hide the crime or escape immediately (though they might try to hide the result later upon regaining composure).
*   **Consciousness:** The sensorium is usually clear; the person is aware of what they are doing.
*   **Memory:** The memory of the act is usually preserved (unlike in Epileptic Automatism).

### Classification / Types of Morbid Impulses
These are often categorized under **Obsessive-Compulsive Disorders** or **Impulse Control Disorders** in modern psychiatry.

| Type | Description |
| :--- | :--- |
| **Kleptomania** | An irresistible urge to steal articles of little or no value. The theft is not for monetary gain but to relieve tension. The stolen items are often discarded or hoarded. |
| **Pyromania** | An irresistible urge to set fire to things (incendiarism). It provides intense fascination or gratification. |
| **Dipsomania** | A periodic, irresistible desire for alcohol (binge drinking) in an otherwise temperate person. |
| **Mutilomania** | An impulse to maim or mutilate animals or people. |
| **[[Trichotillomania]]** | An impulse to pull out one's own hair. |
| **Oniomania** | An uncontrollable urge to make reckless purchases (compulsive shopping). |
| **Sexual Impulse** | Includes exhibitionism, fetishism, and frotteurism. |
| **[[Suicidal Impulse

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
