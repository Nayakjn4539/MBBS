---
status: Exam2
tags: []
subject: Community medicine - kpark
topic: Demography And Family Planning
up: 101.2
---

# Demographic bonus

### **Demographic Bonus (Demographic Dividend / Gift)**

**Definition:** 
The term *<u>demographic bonus</u>* connotes the period when the **dependency ratio in a population declines** because of a rapid decline in fertility. This advantageous window lasts until the dependency ratio eventually starts to rise again due to increasing longevity.

**Key Epidemiological Features:**
*   **Phase in Demographic Cycle:** It is typically seen maximally from **Stage III (Late Expanding phase)** of the demographic cycle onwards.
*   **Mechanism:** A rapid fall in the birth rate leads to a sharp decline in the child dependency ratio. Meanwhile, the population at working ages (15–64 or 25–64 years) grows significantly faster than other dependent age groups.
*   **Root Cause:** It occurs because of higher birth rates in the *previous* demographic phases, followed by a fast switch to small families.

**Prerequisites for Reaping the "Bonus":**
Simply having a large working-age population does not automatically guarantee success. To convert this demographic shift into high economic growth rates, the following investments are mandatory during this period:
1.  **Investment in Health Care**
2.  **Investment in Education and Skill Development**

*If these investments are strategically made, the demographic bonus gives a considerable push to national development and accelerated economic growth.*

---

### **Demographic Bonus vs. Demographic Burden**

| Feature | **Demographic Bonus (Gift)** | **Demographic Burden (Liability)** |
| :--- | :--- | :--- |
| **Core Meaning** | Increase in the economically productive, working-age population, leading to a lower dependency ratio. | Increase in the total dependency ratio. |
| **Primary Cause** | Rapid decline in fertility levels leading to a lower child dependency ratio. | Increasing longevity leading to a high old-age dependency ratio. |
| **Demographic Stage** | Stage III (Late Expanding). | Stage V (Declining). |
| **Impact on Nation** | Provides an opportunity for accelerated economic growth. | Inevitable consequence of demographic transition; increases strain on the productive population. |

---

### **Public Health & Clinical Relevance**
The demographic bonus provides a time-limited "window of opportunity." Public health administrators must prioritize **Family Planning** programs to quickly bring down the Total Fertility Rate (TFR) and Net Reproduction Rate (NRR). Simultaneously, heavy investments must be directed towards adolescent health, maternal & child health (MCH), and vocational training to reap the economic benefits before the population naturally ages into the "demographic burden" phase.

---

### **Mnemonic to Remember**
To easily recall the core concepts of Demographic Bonus, remember the word **BONUS**:
*   **B** – **B**irth rates rapidly decline.
*   **O** – **O**pportunity for accelerated economic growth.
*   **N** – **N**et working-age (reproductive) population increases.
*   **U** – **U**pskilling (Education) and Healthcare investments are mandatory.
*   **S** – **S**tage III (Late expanding phase) of the demographic cycle.

> [!warning] Diagram Alert
> A flowchart showing a high birth rate from Stage 2 transitioning to a low birth rate in Stage 3 -> creating a bulge in the working-age population -> resulting in a decreased dependency ratio -> culminating in the Demographic Bonus and Economic Growth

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
