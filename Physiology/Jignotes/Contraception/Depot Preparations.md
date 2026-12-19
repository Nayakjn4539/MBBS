---
status: pending
tags: []
subject: Physiology
topic: Contraception
up: 1089
---

# Depot Preparations

### Depot Preparations (Long-Acting Contraceptives)

Depot preparations are highly effective, long-acting, and reversible forms of hormonal contraception designed to provide a continuous, slow release of synthetic hormones (primarily progestin) into the bloodstream over an extended period. They eliminate the need for daily pill consumption, thereby increasing patient compliance.

#### Types of Depot Preparations
According to the method of administration and duration of action, depot forms in females are broadly classified into two major categories:

1. **Subcutaneous Implants** 
   * **Example:** Norplant
   * **Hormone released:** Progestin
   * **Route:** Subcutaneous implantation (usually under the skin of the upper arm)
   * **Duration of efficacy:** Effective for **5 years** [i].
   
2. **Intramuscular Injections**
   * **Example:** Medroxy-progesterone acetate (often referred to as DMPA or Depot Provera)
   * **Route:** Intramuscular injection 
   * **Duration of efficacy:** Given **once in 3 months** [i].

#### Mechanism of Action
Because these depot preparations are progestin-based, they share similar physiological mechanisms of action with other [[progesterone]]-only contraceptives (such as the minipill and progestin-releasing IUCDs):

* **Cervical Mucus Alteration:** Thickens the cervical mucus, making it highly viscous and hostile to spermatozoa, effectively preventing sperm from entering the [[uterus]] and reaching the [[fallopian tubes]] [i].
* **Ovulation Inhibition:** Provides negative feedback to the [[hypothalamo-pituitary-ovarian axis]], inhibiting the release of [[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]] (Luteinizing Hormone) and Follicle Stimulating Hormone ([[Follicle-Stimulating Hormone|FSH]]). The absence of an Luteinizing Hormone prevents [[ovulation]] [i].
* **Endometrial Changes:** Alters the cellular and biochemical environment of the endometrium, making it hyperproliferative or atrophic, which acts as a hostile environment to prevent blastocyst implantation if fertilization were to occur [i].

> [!warning] Diagram Alert
> flowchart showing the negative feedback loop of progestin on the hypothalamus and anterior pituitary leading to inhibition of LH and FSH release

#### Efficacy and Effectiveness
Based on the [[World Health Organization#World Health Organization|World Health Organization]] (WHO) contraceptive effectiveness chart:
* **Contraceptive Implants** (like Norplant) fall under the **Most Effective Methods**, yielding **< 2 pregnancies per 100 women years** [i].
* **[[Injectable contraceptives]]** (like Medroxy-progesterone acetate) fall under the **Very Effective Methods**, yielding **3 to 9 pregnancies per 100 women years** [i].

#### Summary Comparison Table

| Feature | Subcutaneous Implants | Intramuscular Injections |
| :--- | :--- | :--- |
| **Preparation Name** | Norplant | Medroxy-progesterone acetate |
| **Hormone Used** | Progestin | Progestin |
| **Route of Administration** | Subcutaneous implantation | Intramuscular injection |
| **Duration of Action** | 5 years | 3 months (12 weeks) |
| **WHO Efficacy Category** | Most effective method | Very effective method |

#### ðŸ’¡ Mnemonic for Depot Preparations
To remember the core features of Depot preparations, think of **"NIMP"**:
* **N**orplant (Implants last 5 years)
* **I**njections (Medroxy-progesterone lasts 3 months)
* **M**ucus thickening (Primary mechanism)
* **P**rogestin-only (The active hormone)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
