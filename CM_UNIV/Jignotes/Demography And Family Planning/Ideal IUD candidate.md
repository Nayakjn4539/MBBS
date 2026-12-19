---
status: pending
tags: []
subject: Community medicine
topic: Demography And Family Planning
up: 270
---

# Ideal IUD candidate

### <u>**Ideal Candidate for Intrauterine Device (IUD) Insertion**</u>

The Planned Parenthood Federation of America (PPFA) has laid down specific guidelines to identify the perfect candidate for an IUD. 

#### **Criteria for an Ideal IUD Candidate**

| Parameter | Ideal Characteristic |
| :--- | :--- |
| **Parity** | Has borne at least one child (Parous). |
| **Pelvic History** | Possesses absolutely no history of pelvic diseases. |
| **Menstrual Cycle** | Experiences normal, regular menstrual periods. |
| **Relationship Status** | Is in a strictly monogamous relationship. |
| **Patient Compliance** | Is motivated and willing to periodically check the IUD tail/thread. |
| **Healthcare Access** | Has easy access to follow-up care and treatment of potential problems. |

*(Note: While these are the ideal parameters, the federation does not strictly rule out women who do not perfectly conform to this exact profile.)*

#### **Mnemonic to remember the criteria: MOM'S PPT**
*(Think of a smart **MOM** giving a **PPT** presentation to her doctor on why she is the perfect candidate!)*

*   **M** – **M**onogamous relationship.
*   **O** – **O**ne or more children already born.
*   **M** – **M**enstrual periods are perfectly normal.
*   **P** – **P**elvic disease history is totally absent.
*   **P** – **P**alpates the IUD tail willingly.
*   **T** – **T**reatment and follow-up access is available.

#### **Clinical Relevance & High-Risk Groups**

*   **Nulliparous Women:** The IUD is generally *not* the method of first choice for women who have never borne a child. They tend to suffer from a significantly higher incidence of expulsions, lower abdominal pain, and pelvic infections compared to parous women. 
*   **Alternative for Nullipara:** If a nulliparous woman cannot use or absolutely refuses other alternative methods of contraception, smaller and more pliable devices like the **Copper-T** are much better suited to accommodate her smaller uterine cavity.
*   **Multiple Sexual Partners:** The American College of Obstetricians and Gynaecologists explicitly stated that IUDs are *not* recommended for women who have multiple sexual partners (or women who have never had children) due to the critically high risk of developing **Pelvic Inflammatory Disease (PID)**, which can culminate in permanent infertility.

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
