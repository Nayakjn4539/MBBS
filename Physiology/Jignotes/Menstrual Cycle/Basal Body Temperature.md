---
status: pending
tags: []
subject: Physiology
topic: Menstrual Cycle
up: 1045
---

# Basal Body Temperature

### Basal Body Temperature (BBT) in the Menstrual Cycle

**Definition and Overview**
*   Basal Body Temperature (BBT) is the lowest body temperature attained during rest, usually measured orally or rectally immediately upon waking up in the morning before any physical activity.
*   In females of reproductive age, BBT exhibits a characteristic biphasic pattern across the menstrual cycle and serves as a key clinical indicator of ovulation. 

**Phases of the Menstrual Cycle and BBT Variations**

| Menstrual Cycle Phase | Dominant Hormone | Basal Body Temperature (BBT) |
| :--- | :--- | :--- |
| **Preovulatory Phase** (Follicular Phase) | [[Estrogen]] | Relatively lower, typically ranging from **36.3°C to 36.8°C**. |
| **[[Ovulation]]** | [[Luteinizing Hormone#Luteinizing Hormone\|Luteinizing Hormone]] (LH Surge) | May show a slight, transient dip just before ovulation, followed immediately by a sharp rise. |
| **Postovulatory Phase** (Luteal Phase) | [[Progesterone]] | Increases by approximately **0.5°C** (roughly 0.5 to 1.0°F) and remains elevated until the next menstruation. |

**Physiological Mechanism of the Temperature Shift**
*   **The Role of Progesterone:** Following ovulation, the ruptured ovarian follicle transforms into the [[corpus luteum]]. 
*   The corpus luteum secretes large amounts of progesterone.
*   Progesterone is strongly **thermogenic**. It acts directly on the thermoregulatory center located in the Adrenal Gland, raising the body's temperature set-point by approximately 0.5°C at the time of ovulation.
*   If [[fertilization]] does not occur, the corpus luteum regresses, progesterone levels fall, and the BBT drops back to baseline just before the onset of menstrual bleeding.

> [!warning] Diagram Alert
> Line graph demonstrating the biphasic shift of Basal Body Temperature over a 28-day menstrual cycle correlating with the hormonal curve of Progesterone rising in the luteal phase

**Clinical Significance and Applications**
1.  **Confirmation of Ovulation:**
    *   BBT is a reliable, non-invasive, and cost-effective indicator of ovulation.
    *   The biphasic shift (lower in the first half, higher in the second half) confirms that ovulation has taken place and a functional corpus luteum has formed.
2.  **[[Family Planning]] and [[Human Immunodeficiency Virus#Contraception|Contraception]]:**
    *   **Rhythm Method / Fertility Awareness:** BBT charting is utilized by couples to determine the fertile period and the safe period. 
    *   Because the ovum survives for about 24-48 hours, tracking the temperature spike helps identify when the fertile window has safely closed for that cycle.
3.  **Infertility Evaluation:**
    *   A monophasic BBT chart (absence of the mid-cycle temperature rise) strongly suggests anovulation (failure to ovulate).

**Guidelines for Accurate BBT Recording**
*   Measurements must be taken using a highly sensitive basal thermometer.
*   Recordings must be done *strictly* at the same time every morning immediately upon waking.
*   The measurement must occur *before* sitting up, talking, eating, or engaging in any muscle activity, as movement or digestion will artificially elevate core body temperature and mask the exact hormonal temperature change.

**Mnemonic for BBT Shift**
> **PRO**gesterone makes you a **PRO** at staying **HOT**!
> (*Progesterone is the thermogenic hormone responsible for the post-ovulatory temperature spike.*)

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
