---
status: pending
tags: []
subject: Physiology
topic: Menstrual Cycle
up: 1036
---

# Secretory Phase

### Secretory Phase of the Menstrual Cycle

**Overview and Duration**
*   **Timing:** Occurs from **Day 15 to Day 28** of a typical 28-day menstrual cycle.
*   **Constancy:** Unlike the variable proliferative phase, the duration of the secretory phase is strictly **constant** (always lasts 14 days).
*   **Ovarian Correlation:** Corresponds precisely with the Luteal phase of the ovarian cycle.

> [!warning] Diagram Alert
> Endometrial thickness and tortuosity of glands along with the hormonal levels (Progesterone/Estrogen) during the 28-day menstrual cycle, highlighting the 15-28 day secretory phase

**Hormonal Regulation**
*   **Primary Hormone:** Driven predominantly by high circulating levels of [[Progesterone]], alongside moderate levels of [[Estrogen]].
*   **Source:** Both hormones are secreted by the [[Corpus luteum]], which forms in the ovary immediately after [[Ovulation]].

**Key Uterine and Endometrial Changes**
The ultimate physiologic goal of the secretory phase is to prepare a highly receptive, nutrient-rich bed for the implantation of a fertilized ovum.
*   **Endometrial Glands:** Become markedly **lengthened and tortuous** (often described as having a corkscrew appearance). 
*   **Epithelial Secretions:** The Epithelial cells of these glands begin to actively release copious secretory products (rich in glycogen, lipids, and proteins) intended to nourish a dividing zygote.
*   **Vascularity:** The Spiral arteries become highly **coiled, dilated, and tortuous**. Overall endometrial vascularity and tissue edema increase significantly to support potential implantation.
*   **Myometrial Excitability:** High levels of Progesterone cause the relaxation of uterine smooth muscle and **decrease the excitability** of the Myometrium. This prevents premature uterine contractions that could expel a newly implanted embryo.

**Clinical Outcomes at the End of the Phase**

*Scenario A: If [[Fertilization]] Does NOT Occur*
1.  The Corpus luteum naturally degenerates and regresses into the non-functional [[Corpus albicans]] (usually by days 24-28).
2.  This regression causes a sharp drop (withdrawal) in the levels of circulating Estrogen and Progesterone.
3.  The falling hormone levels stimulate the Endometrium to release Prostaglandin F2-alpha (PG-F2α).
4.  PG-F2α induces profound **vasoconstriction** of the Spiral arteries.
5.  This localized vascular spasm leads to severe **Ischemia** and **[[Cell Death#Necrosis|Necrosis]]** of the *stratum functionale* (the superficial 2/3rds of the endometrium). The dead tissue is subsequently shed, leading directly to the onset of the [[Menstrual phase]] (bleeding).

*Scenario B: If Fertilization Occurs*
1.  The developing blastocyst implants and its outer layer (syncytiotrophoblast) begins secreting [[Human chorionic gonadotropin]] (hCG).
2.  hCG rescues and maintains the functional life of the Corpus luteum.
3.  The rescued Corpus luteum continues to secrete continuous Progesterone and Estrogen, permanently maintaining the thick, nutrient-rich Endometrium to support the early pregnancy until the [[Placenta Functions|Placenta]] takes over.

**Summary of the Secretory Phase**

| Feature | Characteristic / Change |
| :--- | :--- |
| **Days** | 15 - 28 (constant 14-day duration) |
| **Dominant Hormone** | Progesterone (sourced from the Corpus luteum) |
| **Endometrial Glands** | Lengthened, highly tortuous, actively secreting nutrients |
| **Spiral Arteries** | Coiled, markedly dilated, increased overall vascularity |
| **Myometrium** | Relaxed (excitability suppressed by progesterone) |
| **End of Phase (No pregnancy)** | Prostaglandin F2-alpha release &rarr; Vasoconstriction &rarr; Ischemia &rarr; Menstruation |

**Mnemonic to remember the core themes:**
*The Secretory Phase is the **PRO** phase!*
*   **PRO**gesterone-driven
*   **PRO**motes pregnancy
*   **PRO**vides nourishment (glandular secretions)
*   **PRO**tects the embryo (relaxes the Myometrium)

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
