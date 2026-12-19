---
status: pending
tags: []
subject: Community medicine - kpark
topic: Communicable Diseases - Arthropod-Borne Infections
up: 64.3
---

# Aedes aegypti index

### **<u>Aedes aegypti Index (House Index)</u>**

The **_Aedes aegypti_ index**, commonly referred to as the **House Index (HI)**, is a vital entomological surveillance tool used by the World Health Organization (WHO) to monitor the density of *Aedes* mosquitoes in a given community. 

#### **1. Definition**
Under the International Health Regulations (IHR), the *Aedes aegypti* index is defined as the ratio, expressed as a percentage, between the number of houses (and their premises) in a limited, well-defined area showing **actual breeding of _Aedes aegypti_ larvae**, and the total number of houses examined in that area.

#### **2. Formula**
The index is calculated using the following straightforward formula:

> **Aedes aegypti Index (House Index)** = $\frac{\text{Number of houses showing breeding of Aedes larvae}}{\text{Total number of houses surveyed}} \times 100$

#### **3. Public Health and Clinical Relevance**
Monitoring this index is critical for the prevention and outbreak control of major arboviral diseases transmitted by the *Aedes* mosquito, such as **Dengue, Yellow Fever, Chikungunya, and Zika**.

*   **Endemic Areas:** To ensure freedom from Yellow Fever, the *Aedes aegypti* index should **not be more than 1%** in towns and seaports of endemic areas.
*   **International Ports:** The IHR mandates that all international airports and seaports must be kept free from all types of mosquitoes for a perimeter distance of **400 meters** around the ports. 
*   **Target Level:** At these international ports, the index must strictly be kept at **zero**.

#### **4. Related Aedes Surveillance Indices**
For a complete exam answer, it is important to distinguish the *Aedes aegypti* index (House index) from other closely related larval surveillance indices used in the field:

| **Index Name** | **Numerator** | **Denominator** | **Multiplier** |
| :--- | :--- | :--- | :--- |
| **Aedes aegypti Index (House Index)** | Number of houses positive for *Aedes* larvae | Total number of houses surveyed | 100 |
| **Container Index** | Number of containers positive for *Aedes* larvae | Total number of containers surveyed | 100 |
| **Breteau Index*** | Number of containers positive for *Aedes* larvae | Total number of houses surveyed | 100 |

*(Note: While the Breteau Index is generally considered the most informative for establishing transmission potential, the House Index is the official metric recognized by the IHR for yellow fever surveillance.)*

#### **5. Fun Mnemonics to Remember**
*   **Formula Mnemonic:** To remember the House Index, just say **HI**!
    **H**ouse **I**ndex = **H**ouses **I**nfected / **H**ouses **I**nspected. 
*   **Target Value Mnemonic:** **"Aedes is a ZERO at the port, but the ONE to watch in town!"** 
    *(0% index required at international ports; <1% index required in endemic towns/seaports)*.

> [!warning] Diagram Alert
> A flowchart showing the inspection of 100 houses in a community, with arrows pointing to 5 houses containing larvae-filled pots/tyres, leading into a calculation box showing the House Index formula yielding 5%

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
