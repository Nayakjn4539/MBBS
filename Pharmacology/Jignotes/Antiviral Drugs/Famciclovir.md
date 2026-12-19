---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1088
---

# Famciclovir

### Overview and Chemistry
Famciclovir is an orally effective antiviral drug belonging to the class of acyclic guanine nucleoside analogs. It functions as an ester prodrug of penciclovir and was specifically developed to overcome the poor oral absorption profile of its parent compound. Once absorbed, it is rapidly converted into the active moiety, penciclovir, which exerts the primary antiviral effects. 

### Mechanism of Action
Famciclovir shares its core mechanism of action with other guanosine analogs like [[acyclovir]]:
1. **Absorption and Conversion:** Upon oral administration, the prodrug is rapidly absorbed and enzymatically converted by first-pass metabolism in the liver and intestines into the active compound, penciclovir.
2. **Initial Phosphorylation:** Penciclovir enters the virally infected cells and requires activation by a virus-specific enzyme, viral thymidine kinase, which converts it into a monophosphate form.
3. **Subsequent Phosphorylation:** Host cellular kinases then further phosphorylate the molecule to form the active triphosphate metabolite, penciclovir triphosphate.
4. **Target Inhibition:** This active triphosphate competitively inhibits the viral [[DNA polymerase]] enzyme. 
5. **Chain Termination:** Incorporation of the triphosphate into the growing viral DNA chain leads to the inhibition of viral DNA synthesis and ultimately halts viral replication.

*Key Pharmacodynamic Note:* While its mechanism is similar to acyclovir, the active metabolite of famciclovir (penciclovir triphosphate) possesses a significantly prolonged **intracellular half-life** (>8 hours), allowing for less frequent dosing intervals. However, it lacks activity against acyclovir-resistant strains of herpesviruses.

> [!warning] Diagram Alert
> Flowchart demonstrating the metabolic conversion of oral Famciclovir to Penciclovir, followed by sequential phosphorylation by viral thymidine kinase and host cellular kinases, culminating in the inhibition of viral DNA polymerase

### Antimicrobial Spectrum & Clinical Indications
Famciclovir exhibits a highly targeted spectrum of activity primarily against viruses in the Herpesviridae family, with some crossover activity.
*   **[[Herpes Simplex Virus]] (HSV-1 & HSV-2):** Highly effective for primary and recurrent [[genital herpes]] and herpes labialis (cold sores).
*   **[[Varicella-Zoster Virus]] (VZV):** Used for the treatment of [[HSV Infection|herpes zoster]] (shingles). Early administration in an outbreak reduces the *duration* of post-herpetic neuralgia, though it does not reduce the overall *incidence* of the condition.
*   **[[Epstein-Barr Virus]] (EBV):** Demonstrates clinical activity against EBV infections.
*   **[[Viral Hepatitis B and C\|Hepatitis B Virus]] (HBV):** Demonstrates some antiviral activity against HBV and serves as a less active alternative to [[lamivudine]] for cases of chronic [[hepatitis B]].

### Pharmacokinetics
| Parameter | Description |
| :--- | :--- |
| **Route of Administration** | Oral (highly effective). |
| **Bioavailability** | High; as an ester prodrug, its oral bioavailability is significantly greater than that of acyclovir and topical penciclovir. |
| **Metabolism** | Rapidly converted to penciclovir post-absorption. |
| **Half-life** | Systemic half-life is relatively short, but the *intracellular half-life* of the active triphosphate form is very long (>8 hours). |

### Dosage and Administration
The dosage adjustments depend on the type and severity of the viral infection, as well as the immune status of the patient. 

*   **Primary Genital Herpes (1st episode):** 250 mg taken three times a day (TDS) for 5 to 10 days.
*   **Recurrent Genital Herpes:** 250 mg taken twice a day (BD) for prolonged suppressive periods. 
*   **Herpes Zoster and Herpes Labialis:** 500 mg taken three times a day (TDS) for 7 to 10 days.
*   **Immunocompromised Patients:** Up to 500 mg twice a day (BD) to aggressively suppress recurrent genital HSV infections.

*(Available under trade names such as **FAMTREX** and **FAMIRAX** in 250 mg and 500 mg tablet formulations)*.

### Adverse Effects
Famciclovir is generally well-tolerated, but can cause a mild array of side effects.
*   **Central Nervous System:** Headache (most common), mental confusion.
*   **Gastrointestinal:** Nausea, loose motions (diarrhea).
*   **Dermatological:** Itching, skin rashes.

### Mnemonic
To easily remember the defining features of Famciclovir, think of the acronym **"FAM"**:
*   **F** - **F**ast absorption (high bioavailability due to being a prodrug).
*   **A** - **A**ctivated by viral thymidine kinase.
*   **M** - **M**etabolized into penciclovir (the active drug).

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
