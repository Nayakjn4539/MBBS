---
status: pending
tags: []
subject: Pharmacology
topic: Sulfonamides, Cotrimoxazole And Quinolone
up: 927
---

# Pefloxacin

Pefloxacin is a synthetic fluoroquinolone antimicrobial agent. It is specifically a methyl derivative of [[norfloxacin]] and shares the general characteristics of the [[Fluroquinolones|fluoroquinolones]] class but possesses distinct pharmacokinetic advantages.

#### Pharmacokinetics
*   **Absorption and Solubility:** It is highly lipid-soluble and is completely absorbed after oral administration (oral bioavailability is 90–100%). It penetrates tissues better and attains higher plasma concentrations compared to many other fluoroquinolones.
*   **Distribution:** It has a volume of distribution of 2 L/kg and plasma protein binding of 20–30%. 
*   **CNS Penetration:** Its passage into the [[cerebrospinal fluid]] (CSF) is greater than other fluoroquinolones, making it effective for the treatment of meningeal infections.
*   **Metabolism:** Pefloxacin is highly metabolized in the liver (about 85%). It is partly metabolized into norfloxacin, which is an active metabolite that contributes to its overall antimicrobial activity.
*   **Half-life and Accumulation:** It has a long elimination half-life (t½) of 8–14 hours. Because of this long half-life, the drug cumulates on repeated dosing, achieving plasma concentrations that are twice as high as those seen after a single dose.
*   **Excretion:** Due to its extensive hepatic metabolism, the dose of pefloxacin must be reduced in patients with [[Chronic Liver Disease|liver disease]]. However, no dose modification is required in patients with renal insufficiency.

#### Clinical Uses
*   Because it achieves high plasma and tissue concentrations on repeated dosing, it is effective for a variety of **systemic infections**.
*   Its excellent penetration into the CNS makes it a suitable choice for **meningeal infections**.

#### Dosage and Administration
*   **Routes:** Oral and Intravenous (i.v.).
*   **Oral Dose:** 200 mg or 400 mg tablets, which should be taken with meals.
*   **Intravenous Dose:** 400 mg/5 ml injection. 
    *   *Important Administration Note:* The injection must be diluted in 100–250 ml of glucose solution. It **must not be diluted in saline**, because pefloxacin precipitates in the presence of chloride (Cl⁻) ions.

#### Preparations
*   **Brand Name:** PELOX (200 mg, 400 mg tablets; 400 mg/5 ml injection).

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
