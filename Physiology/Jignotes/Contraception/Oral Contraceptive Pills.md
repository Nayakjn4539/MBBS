---
status: pending
tags: []
subject: Physiology
topic: Contraception
up: 1088
---

# Oral Contraceptive Pills

### Classification and Types of Oral Contraceptive Pills (OCPs)

Oral Contraceptive Pills are highly effective (99–100% efficacy or <1% failure rate) pharmacological agents used primarily to prevent pregnancy. They are formulated using synthetic hormones because synthetic preparations (such as those with an ethinyl group) have a significantly longer half-life than natural hormones and resist rapid hepatic metabolism.

| Type of Pill                             | Composition                                                                  | Dosage Regimen                                                                    | Primary Mechanism of Action                                                                                                      |
| :--------------------------------------- | :--------------------------------------------------------------------------- | :-------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------- |
| **Combined Pill** (e.g., MALA-N, MALA-D) | [[Estrogen]] + [[Progesterone]] (30–35 mcg estrogen & 0.5–1 mg progesterone) | 21 pills taken daily (e.g., 5th to 25th day of cycle), followed by a 7-day break. | Prevents [[Ovulation]] & [[Implantation]]; thickens `Cervical mucus.                                                             |
| **Sequential Pill**                      | High dose estrogen + moderate dose progesterone                              | Estrogen only for the first 15 days, then both hormones for the next 5 days.      | Inhibits `Ovulation` via suppression of LH & FSH.                                                                                |
| **Minipill** (Progesterone-only pill)    | Only low-dose `Progesterone`                                                 | Taken daily without a break.                                                      | Thickens `Cervical mucus`; inhibits [[Luteinizing hormone]] (LH) and [[Follicle-stimulating hormone]] (FSH); inhibits ovulation. |
| **Post-Coital Pill** (e.g., RU 486)      | Combined pill (High dose)                                                    | Double dose (2 pills) within 72 hours of coitus.                                  | Prevents `Implantation` of the fertilized egg; can also induce abortion.                                                         |

### Hormone Components

- **Synthetic Estrogens:** `Ethinyl estradiol and `Mestranol.
- **Synthetic Progestins:** `Norethindrone, `Ethynodiol, and `Norgestrel.

### Mechanism of Action

> [!warning] Diagram Alert
> Flowchart showing the mechanism of action of oral contraceptive pills via feedback inhibition of the hypothalamo-pituitary-gonadal axis

1.  **Feedback Inhibition:** The combination of `Estrogen` and `Progesterone` exerts a strong negative feedback inhibition on the release of [[Gonadotropin-releasing hormone]] (GnRH) from the hypothalamus, as well as `Follicle-stimulating hormone`and`Luteinizing hormone`from the anterior pituitary. This completely halts follicular development and prevents the LH surge, thereby inhibiting`Ovulation`.
2.  **Cervical Mucus Alteration:** The progesterone component makes the `Cervical mucus` thick and viscous, drastically reducing sperm motility and preventing sperm from entering the uterus and fallopian tubes.
3.  **Endometrial Changes:** Progesterone inhibits the normal estrogen-induced proliferation of the `Endometrium. It causes the uterine lining to become inhospitable (or hyperproliferative/desynchronized), effectively preventing `Implantation` even if fertilization somehow occurs.

### Administration Regimen

- **Standard 21-Day Pack:** Pills are initiated on the 5th day of the menstrual cycle and taken continuously until the 25th day (21 days total).
- **Withdrawal Period:** This is followed by a 5 to 7-day pill-free interval (or placebo pills), during which circulating hormone levels drop, triggering **withdrawal bleeding** (menstrual flow). The cycle is then restarted.

### Adverse Effects of OCPs

\*Mnemonic to remember adverse effects of OCPs: **BOLD THD\***

- **B**reast and endometrial cancer risk increased
- **O**besity (weight gain)
- **L**ibido loss
- **D**epression and sleep disturbances
- **T**hromboembolism (Estrogen increases clotting factors I, V, VIII, and X, leading to a state of `Hypercoagulation)
- **H**ypertension
- **D**iabetes

### Other Oral Contraceptives

#### Non-Steroidal Contraceptives

- [[Centchroman]]: A non-steroidal, once-a-week oral contraceptive pill.

#### Male Contraceptive Pills

While male chemical contraception is largely experimental, the following approaches exist:

- `Gossypol: Markedly reduces sperm count but is **not recommended** due to severe toxic side effects.
- **High-Dose [[Testosterone]]:** Inhibits GnRH and LH through negative feedback, halting [[Spermatogenesis]]. However, it produces significant side effects like water retention and requires careful monitoring.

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
