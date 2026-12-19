---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 198
---

# Chicken Pox

### **Chickenpox (Varicella)**

**Etiology and Pathogenesis**
*   **Causative Organism:** It is caused by the Varicella Zoster Virus (VZV).
*   **Pathogenesis:**
    *   **Entry and Primary Phase:** The virus enters the respiratory epithelium, where it multiplies and causes initial viraemia.
    *   **Secondary Phase:** A second viraemic phase occurs, disseminating the virus to the skin and causing the cutaneous lesions to appear in successive crops.
    *   **Latency:** Following the acute infection, the virus travels to and enters the sensory ganglia, where it becomes latent. 
    *   **Reactivation:** Subsequent reactivation of this latent virus in the future leads to [[HSV Infection|herpes zoster]] (shingles) and its associated neurological features.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Varicella Zoster Virus from respiratory entry to viral latency in the sensory ganglia

**Epidemiology**
*   **Incubation Period:** Ranges from 10 to 21 days.
*   **Period of Infectivity:** The patient remains highly infectious until all the skin lesions are *completely scabbed*.

**Clinical Features**
Chickenpox is an acute, highly contagious febrile exanthematous illness.
*   **Prodromal Stage:** 
    *   Lasts for 1 to 2 days (24–48 hours) before the appearance of the rash.
    *   Characterized by high-grade fever (can rise to 104-106°F), malaise, and headache.
*   **Rash Characteristics:**
    *   **Distribution:** Exhibits a **centripetal spread**. It typically begins on the face or trunk and spreads to the extremities. The rash also involves the palms, soles, oropharynx, and vaginal mucosa.
    *   **Evolution:** The lesions rapidly progress through multiple stages over 1 to 2 days: erythematous papules $\rightarrow$ clear fluid-filled vesicles $\rightarrow$ pustules $\rightarrow$ **crusts/scabs**. 
    *   **Classic Appearance:** The vesicles typically feature a surrounding ring of erythema, classically described as *"dew drops on a rose petal"*.
    *   **Pleomorphism:** Fresh crops of rashes keep erupting over several days. A hallmark feature of Chickenpox is its pleomorphic vesicular rash, meaning **all stages of the rash (papules, vesicles, pustules, and crusts) can be seen simultaneously** in the same patient.
    *   **Symptoms:** The rash is associated with intense pruritus (itching).
    *   **Resolution:** By the end of 1 week, most lesions form scabs. The scabs eventually fall off, leaving faint scars that usually disappear over time.

> **Mnemonic to remember Rash Evolution:** **E**very **V**esicle **P**roduces **C**rusts (**E**rythematous papule $\rightarrow$ **V**esicle $\rightarrow$ **P**ustule $\rightarrow$ **C**rust)

**Diagnosis**
*   The diagnosis is largely clinical, relying on the characteristic appearance and evolution of the pleomorphic skin lesions.
*   **Laboratory Findings:** May reveal a transient leucopenia for a few days and a temporary elevation in liver enzymes.

**Treatment and Management**
*   **Supportive Care:** For healthy children presenting with mild disease, management is entirely symptomatic and supportive (e.g., antipyretics for fever, antipruritics to prevent scratching and secondary infection).
*   **Antiviral Therapy:**
    *   **Drug of Choice:** [[Acyclovir]] is a specific, safe, and effective antiviral agent for VZV.
    *   **Dosage:** Administered orally at a dose of 20 mg/kg per dose, given 4 times a day for a total of 5 days.
    *   **Timing:** Treatment must be initiated early to maximize efficacy in limiting the spread of the disease and eliminating the virus. If Acyclovir is started 3 days or later after the onset of the rash, it may fail to prevent further spread.
*   **Prophylaxis in High-Risk Groups:**
    *   Varicella-zoster immunoglobulin (VZIG) is specifically recommended for post-exposure prophylaxis in individuals at high risk for severe varicella complications, such as neonates and immunosuppressed patients.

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
