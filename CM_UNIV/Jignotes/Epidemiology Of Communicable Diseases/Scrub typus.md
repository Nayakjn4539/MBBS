---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 153
---

# Scrub typus

### **Scrub Typhus (Tsutsugamushi Disease / Mite Typhus)**

**Scrub typhus** is a widespread zoonotic rickettsial disease caused by the bite of an infected larval mite. It is commonly found in scrubby terrain, forests, and semi-desert conditions, especially during the summer. 

---

#### **1. Epidemiological Determinants**

| **Factor** | **Description** |
| :--- | :--- |
| **Agent** | *Rickettsia tsutsugamushi* (also known as *Orientia tsutsugamushi*, *R. orientalis*, or *R. akamushi*). |
| **Vector** | **Trombiculid Mite** (Specifically the <u>larval stage</u> known as a **Chigger**). Important species include *Leptotrombidium deliense* (in India) and *L. akamushi*. |
| **Reservoir** | **Mites** act as the *true reservoir* (infection is maintained transovarially from one generation to the next). Small mammals and wild rodents (field mice, rats, shrews) also act as reservoirs. |
| **Natural Host** | Wild rodents. **Man is merely an accidental, dead-end host**. |

*Note on Vector Life Cycle:* The nymphal and adult stages of the mite are free-living in the soil and *do not* feed on vertebrate hosts. **Only the larva (chigger) feeds on vertebrate hosts** and picks up/transmits the rickettsiae. Therefore, the larval stage serves as *both* a reservoir and a vector.

#### **2. Transmission Dynamics**

*   **Mode of Transmission:** Bite of an infected larval mite (chigger).
*   **Human-to-Human Transmission:** There is **no direct person-to-person transmission**.
*   **Transmission Cycle:** 
    Mite → Rats/Mice → Mite → Rats/Mice (Natural cycle)
    Mite → **Man** (Accidental spillover)

> [!warning] Diagram Alert
> Flowchart showing the transmission cycle of Scrub Typhus, highlighting the transovarial transmission in mites and the accidental spillover to humans via the larval chigger bite

#### **3. Incubation Period**
*   **Usually 10 to 12 days**. 
*   Can range anywhere from 5 to 21 days. 

#### **4. Clinical Picture**
The disease resembles epidemic typhus clinically but has a few distinct hallmarks:
*   **Acute Onset:** High-grade fever (104°F–105°F), chills, severe headache, malaise, and profound prostration.
*   **Lymphadenopathy:** Generalized lymph node enlargement and lymphocytosis are common.
*   **Rash:** A macular rash appears around the **5th day of illness**.
*   **Eschar (Pathognomonic Sign):** A painless, punched-out ulcer covered with a blackened scab. It marks the exact location of the mite bite. 

> **Clinical Relevance:** Always conduct a thorough full-body skin examination looking for the classic "Eschar" in acute undifferentiated fever cases, especially in patients with a history of camping, hiking, or working in agricultural/forest areas. 

#### **5. Diagnosis**
1.  **Weil-Felix Reaction:** Strongly positive with the **Proteus strain OXK**. 
2.  **Animal Inoculation:** The diagnosis can be definitively confirmed by inoculating the patient's blood into mice and isolating the organisms. 

#### **6. Treatment**
*   **Drug of Choice:** **Tetracycline** (or Doxycycline). 
*   **Alternative:** Chloramphenicol. 
*   *Note:* With proper antibiotic therapy, the mortality rate is practically nil. In untreated cases, pyrexia eventually falls by lysis in the 3rd week, but case fatality can range from 1% to 30%.

#### **7. Vaccination**
*   **Currently, there is no effective vaccine available** for the prevention of scrub typhus. 

#### **8. Prevention and Control**
Since there is no vaccine, control is heavily based on environmental regulation and personal protection:
1.  **Vector Control:** 
    *   Clearing the vegetation and scrub where rats and mice live.
    *   Application of residual insecticides such as **lindane** or **chlordane** to the ground and surrounding vegetation. 
2.  **Personal Prophylaxis:** 
    *   **Miticidal chemicals:** Impregnating clothes and blankets with chemicals like **benzyl benzoate**.
    *   **Repellents:** Application of mite repellents such as **Diethyltoluamide (DEET)** or **Dibutyl phthalate (DBP)** to exposed skin surfaces before entering infected grass or forests.

---

### 💡 **Mnemonic to Remember Scrub Typhus:**
Think of the acronym **"SCRUB"**

*   **S** - **S**crub terrain (habitat) / **S**ummer season
*   **C** - **C**higger bite (only the <u>larva</u> transmits)
*   **R** - **R**ickettsia tsutsugamushi (Causative agent)
*   **U** - **U**lcer with a black scab (**Eschar**)
*   **B** - **B**lock it with Tetracycline / Doxycycline

*Funny memory hook for the Diagnostic Test:* 
"In the **SCRUB**, you will find an **OX**... **K**?" 
*(Weil-Felix reaction is positive for Proteus **OXK**)*.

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
