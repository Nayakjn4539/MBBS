---
status: pending
tags: []
subject: Community Medicine
topic: INTERNATIONAL HEALTH
up: 460
---

# CARE -India
**(Cooperative for Assistance and Relief Everywhere)**

**CARE** is one of the world's largest independent, non-profit, and non-sectarian international relief and development organizations. It was founded in North America in 1945 in the wake of the Second World War.

#### **1. Operations in India**
*   **Inception:** CARE began its operations in India in **1950**.
*   **Partnership:** It works in close partnership with the Government of India, State Governments, and Non-Governmental Organizations (NGOs).
*   **Coverage:** Currently, it has projects in states like Andhra Pradesh, Bihar, Madhya Pradesh, Maharashtra, Orissa, Rajasthan, Uttar Pradesh, and West Bengal.

#### **2. Evolution of Objectives**
CARE's focus in India has shifted over the decades to align with national needs:

| Time Period | Primary Focus |
| :--- | :--- |
| **Till 1980s** | The primary objective was to provide food for children in the age group of **6–11 years**. The largest CARE activity was the Mid-day meal scheme for primary school children. |
| **Mid-1980s Onwards** | The focus shifted to providing food support in the [[ICDS Scheme\|Integrated Child Development Services (ICDS)]] program and developing programs in health and income supplementation. |

#### **3. Key Health and Nutrition Projects**
CARE-India has been instrumental in implementing various projects focusing on women and child health:
*   **Integrated Nutrition and Health Project (INHP)**.
*   **Better Health and Nutrition Project**.
*   **Anemia Control Project**.
*   **Child Survival Project**.
*   **Improving Women's Health Project**.
*   **Improved Health Care for Adolescent Girls' Project**.
*   **Improving Women's Reproductive Health and Family Spacing Project**.
*   **Konkan Integrated Development Project**.

#### **4. Other Areas of Assistance**
Apart from health and nutrition, CARE has provided help in sectors such as:
*   Agriculture.
*   Medicine.
*   Education.
*   Emergency aid and long-term development assistance.

---
### **Mnemonic for CARE Projects**
To remember the core areas of CARE-India, remember: **"CARE for W.A.N.C."**

*   **W** - **W**omen’s Health & Reproductive Health
*   **A** - **A**nemia Control & Adolescent Girls
*   **N** - **N**utrition (ICDS & Mid-day meal history)
*   **C** - **C**hild Survival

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
