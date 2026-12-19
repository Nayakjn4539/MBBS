---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 160
---

# Non-STD causing Treponema

### Non-Venereal Treponematoses

The genus *Treponema* includes slender, spirally coiled spirochetes. While *[[Treponema pallidum]]* subspecies *pallidum* is notorious for causing the sexually transmitted disease [[syphilis]], there are other pathogenic species and subspecies that cause non-venereal treponematoses. These organisms are virtually indistinguishable from each other in morphology, antigenic structure, and genetic composition.

> [!warning] Diagram Alert
> Table or flowchart comparing the transmission routes and primary skin lesions of Yaws, Endemic Syphilis, and Pinta

#### Classification of Non-STD Causing Treponemes

| Disease | Causative Agent | Mode of Transmission |
| :--- | :--- | :--- |
| **[[Yaws]]** | *Treponema pertenue* | Direct skin-to-skin contact |
| **Endemic syphilis** | *Treponema endemicum* | Household contacts (kissing, sharing utensils) |
| **Pinta** | *Treponema carateum* | Direct skin-to-skin contact |
*(Table based on Source)*

> **Mnemonic to remember the Non-Venereal Treponemes and their diseases:** 
> **YEP, PEC!**
> *   **Y**aws = *Treponema* **P**ertenue
> *   **E**ndemic syphilis = *Treponema* **E**ndemicum
> *   **P**inta = *Treponema* **C**arateum

---

### Specific Non-Venereal Diseases

#### 1. Yaws (Framboesia)
*   **Agent:** *Treponema pertenue* (an evolutionary variant of *T. pallidum*).
*   **Transmission:** Direct skin-to-skin contact.
*   **Incubation Period:** Approximately 3 to 4 weeks.
*   **Clinical Manifestations:** 
    *   The primary lesion is called a **"mother yaw"**.
    *   It presents as an extragenital papule on the extremities.
    *   In warm, moist weather, this papule enlarges to become papillomatous or raspberry-like, which is why the disease is also termed **framboesia**.

#### 2. Endemic Syphilis (Bejel)
*   **Agent:** *Treponema endemicum*.
*   **Transmission:** Highly contagious through household contacts, such as kissing and sharing utensils.

#### 3. Pinta
*   **Agent:** *Treponema carateum*.
*   **Transmission:** Direct skin-to-skin contact.
*   **Clinical Manifestations:** Over time, the skin lesions of Pinta become depigmented, eventually forming white achromic lesions.

---

### Laboratory Diagnosis
Because all non-venereal treponemes share nearly identical antigenic properties with the syphilis-causing *Treponema pallidum*, diagnosis heavily relies on clinical correlation and standard syphilis diagnostic methods.

*   **Clinical Presentation:** Diagnosis is primarily based on the appearance of characteristic skin lesions and patient history (endemic region, non-sexual contact).
*   **Microscopy:** Demonstration of the organisms is possible using **dark ground microscopy**.
*   **Serology:** The standard **[[Syphilis#Serological Tests|serological tests]]** used for venereal syphilis are fully cross-reactive and can be used for the diagnosis of these non-venereal treponematoses. Currently, there is no specific laboratory test available that can successfully differentiate between the various *Treponema* species or subspecies causing these conditions.

---

### Treatment
*   **Drug of Choice:** Both the patients and their close contacts can be effectively treated with **benzathine penicillin**.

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
