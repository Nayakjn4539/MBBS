---
status: pending
tags: []
subject: Pharmacology
topic: Antiamoebic Drugs
up: 1206
---

# Treatment of Amoebic Liver Abscess

An amoebic liver abscess is a severe complication of extraintestinal [[amoebiasis]] caused by the protozoan *[[Entamoeba histolytica]]*. Complete eradication of the trophozoites from the liver is critical to successfully cure the patient and avoid relapses. 

#### 1. Principles of Management
*   **Systemic Tissue Amoebicides:** Used to eliminate the invading trophozoites from the hepatic tissue.
*   **Luminal Amoebicides:** Systemic therapy must **always** be followed by a luminal agent to eradicate any surviving cysts in the colon, thereby preventing relapse and eliminating the asymptomatic carrier state.
*   **Surgical/Procedural Intervention:** Indicated only for specific complicated or refractory cases.

#### 2. First-Line Pharmacotherapy
*   **[[Metronidazole]]:** The absolute drug of choice for amoebic liver abscess, effective in >95% of cases. 
    *   *Route:* Critically ill patients or those with severe vomiting should initially receive intravenous (IV) Metronidazole. Once clinical improvement occurs, they should be stepped down to oral dosing, as the oral bioavailability of Metronidazole is nearly complete. 
    *   *Duration:* A single 10-day course is generally sufficient to kill all viable amoebae in the liver abscess. 
*   **[[Tinidazole]]:** An equivalent first-line alternative to Metronidazole offering a similar efficacy profile.

#### 3. Subsequent Luminal Eradication (Mandatory)
Because systemic agents like Metronidazole or [[Chloroquine]] do not achieve adequate concentrations in the gut lumen, they must be followed by a luminal amoebicide. 
*   **Antiamoebic Drugs:** Highly effective for eliminating surviving cysts.
*   **[[Paromomycin]]:** An aminoglycoside that acts directly in the gut lumen.
*   **Iodoquinol:** An alternative luminal agent utilized after systemic therapy.

#### 4. Alternative or Add-on Agents (Refractory Cases)
In cases of poor response to standard nitroimidazoles, alternative tissue amoebicides are utilized:
*   **Chloroquine:** A 4-aminoquinoline that completely absorbs from the upper GI tract and strongly concentrates in the liver. It selectively kills the trophozoites in hepatic tissue but is completely ineffective for intestinal amoebiasis. It can be added to the regimen if there is a poor response to Metronidazole.
*   **[[Dehydroemetine]] / [[Emetine]]:** Highly toxic systemic amoebicides used strictly as reserve agents if Metronidazole cannot be administered or if it fails. Dehydroemetine is preferred over Emetine as it is less cumulative and relatively less cardiotoxic. Due to cumulative toxicity, treatment should not exceed 10 days.

#### 5. Role of Aspiration and Surgical Intervention
*   **Medical Cure:** Abscesses up to 10 cm in diameter can usually be cured medically with Metronidazole without requiring any drainage. Notably, large abscess cavities can take months to completely resolve radiologically, even after all trophozoites have been killed and the patient improves clinically.
*   **Indications for Drainage:** Aspiration or surgical intervention is indicated if there is failure of Metronidazole therapy or if a remarkably large abscess has formed.

> [!warning] Diagram Alert
> Flowchart detailing the stepwise approach to treating an amoebic liver abscess, starting from IV/oral Metronidazole therapy, moving to luminal cyst eradication, and showing pathways for refractory cases involving Chloroquine or therapeutic aspiration

---
**Mnemonic to remember Amoebic Liver Abscess Treatment:**
**"M.D. Cares Livers"**
*   **M**etronidazole (First-line systemic)
*   **D**ehydroemetine (Reserve systemic)
*   **C**hloroquine (Alternative systemic, concentrates in liver)
*   **L**uminal agents (**L**ater given to clear cysts: Paromomycin, Iodoquinol, Diloxanide)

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
