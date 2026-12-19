---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 177
---

# What is the mode of transmission of Scrub Typhus

### **Scrub Typhus (Tsutsugamushi Fever / Mite Typhus)**

Scrub typhus is the most widespread rickettsial disease, predominantly affecting adult workers who frequent jungles, hills, and forested areas. 

> [!warning] Diagram Alert
> Life cycle and transmission cycle of Scrub Typhus illustrating the mite-rodent-mite cycle and human as an accidental host

#### **1. Epidemiological Determinants**

| **Parameter** | **Details** |
| :--- | :--- |
| **Causative Agent** | *<u>Rickettsia tsutsugamushi</u>* (also known as *Orientia tsutsugamushi* or *R. orientalis*). |
| **Vector** | **Trombiculid Mite** (*Leptotrombidium deliense* in India and *L. akamushi* in Japan). |
| **Reservoir / Natural Host** | The **Trombiculid mite** is the true reservoir, maintaining the infection transovarially from one generation to the next. Small mammals like field mice, rats, and shrews act as amplifying hosts in a *mite-rodent-mite* cycle. |

> **💡 Funny & Useful Mnemonic for Agent & Vector:**
> *"**Mite** go for **Tsu-Tsu** in the **Shrubs**!"*
> (**Mite** = Trombiculid mite vector; **Tsu-Tsu** = *R. tsutsugamushi*; **Shrubs** = Scrub typhus).

#### **2. Mode of Transmission**
*   **Bite of Infected Mite:** The disease is transmitted to humans exclusively by the bite of an infected **larval mite** (also called a *chigger* or *redbug*). 
*   *Note:* The nymphal and adult stages of the mite are free-living in the soil and do not feed on vertebrate hosts; *only the 6-legged larvae are parasitic*. When the infected larva attaches to human skin, it sucks lymph and tissue fluids, simultaneously introducing the rickettsiae into the host.

#### **3. Risk of Human-to-Human Transmission**
*   **None.** Scrub typhus is **not** directly transmitted from person to person.

#### **4. Incubation Period**
*   Usually **10 to 12 days**, but it can vary anywhere from 5 to 21 days.

#### **5. Clinical Picture**
The clinical onset is highly acute and resembles epidemic typhus. 
*   Sudden chills and high-grade fever (104°–105°F).
*   Intense headache, severe myalgia, malaise, and prostration.
*   A **macular rash** appears around the 5th day of illness.
*   Generalized lymphadenopathy and lymphocytosis are extremely common features.

> **🔍 Clinical Relevance:** 
> A pathognomonic sign to always look for during physical examination is the **Eschar**—a characteristic punched-out skin ulcer covered with a blackened scab. This painless lesion precisely marks the location of the initial mite bite and is a massive clinical clue in diagnosing scrub typhus in an endemic setup.

> **💡 Mnemonic to remember the Clinical Picture (ESCHAR):**
> **E** - **E**ruption (Macular rash on the 5th day)
> **S** - **S**crub typhus
> **C** - **C**hills & High fever
> **H** - **H**eadache & prostration
> **A** - **A**denopathy (Generalized lymphadenopathy)
> **R** - **R**ickettsia tsutsugamushi

#### **6. Diagnosis**
*   **Serology:** The **Weil-Felix reaction** becomes strongly positive specifically with the **Proteus strain OXK**. *(Note: It is often unreliable, being positive in only about 50% of cases)*.
*   **Isolation:** The diagnosis can be definitively confirmed by inoculating the patient's blood into mice and isolating the organisms from them.

#### **7. Treatment**
*   **Drug of Choice:** *<u>Tetracycline</u>*. 
*   With proper and timely antibiotic therapy, the mortality rate is virtually nil.

#### **8. Vaccination**
*   Currently, **no effective vaccine** is available for the prevention of scrub typhus.

#### **9. Prevention and Control**
Since there is no vaccine, control revolves around breaking the vector-host chain and personal protection:
1.  **Vector & Reservoir Control:** Clearing away the scrub vegetation where rats, mice, and mites thrive. 
2.  **Chemical Control:** Application of insecticidal chemicals such as *lindane* or *chlordane* directly to the ground and surrounding vegetation.
3.  **Personal Prophylaxis:** 
    *   Avoiding sitting or lying directly on infected grass in notorious areas.
    *   Impregnating clothes and blankets with miticidal chemicals like *benzyl benzoate*.
    *   Applying mite repellents such as *diethyltoluamide (DEET)* or *dibutyl phthalate (DBP)* to exposed skin surfaces before entering scrubby terrains.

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
