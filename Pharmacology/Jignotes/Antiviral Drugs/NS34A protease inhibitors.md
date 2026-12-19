---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1122
---

# NS34A protease inhibitors

### Mechanism of Action
NS3/4A protease inhibitors are a critical class of direct-acting antivirals used in the treatment of [[Hepatitis C|Hepatitis C Virus]] (HCV). These agents act directly on the [[Inhibitors of RNA Synthesis|RNA polymerase]] and viral replication machinery. Specifically, NS3/NS4A protease inhibitors prevent the processing of the single polyprotein encoded by the HCV RNA into its individually active viral proteins. NS3 itself is a serine protease, which relies on accessory proteins to function properly in the viral life cycle. By blocking this post-translational cleavage, the drugs effectively halt viral maturation and replication.

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of action of NS3/NS4A protease inhibitors blocking the cleavage of the HCV polyprotein into mature viral proteins

### Notable Agents and Combinations
NS3/4A protease inhibitors are almost exclusively utilized in combination with other direct-acting antivirals (such as [[NS5A inhibitors]] or NS5B polymerase inhibitors) to prevent resistance and maximize the sustained virologic response. 

Common agents in this class (typically recognizable by the suffix **"-previr"**) include:
*   **[[Simeprevir]]**
*   **Paritaprevir**: Often co-formulated with [[ritonavir]] (as a pharmacokinetic booster) and ombitasvir.
*   **Grazoprevir**: Co-formulated with elbasvir.
*   **[[Glecaprevir]]**: Co-formulated with [[pibrentasvir]].
*   **Voxilaprevir**: Formulated as a triple combination with [[sofosbuvir]] and [[velpatasvir]] (often utilized as a second-line treatment for patients who have previously failed other direct-acting antiviral regimens).

> **Mnemonic for Drug Class Identification:**
> **P-R-E-V-I-R** stands for **PR**otease **V**iral **I**nhibito**R**. If the HCV drug ends in "-previr", it inhibits the NS3/4A protease.

### Pharmacokinetics and Metabolism
The pharmacokinetic profile of these agents plays a major role in their clinical application and dosage adjustments:
*   **Excretion:** Drugs in this class are heavily reliant on biliary excretion rather than renal clearance. For example, approximately 94% of voxilaprevir and >90% of grazoprevir are eliminated through the feces. 
*   **Metabolism:** These inhibitors are partially eliminated by oxidative metabolism, primarily driven by the hepatic CYP3A enzyme system. 
*   **Transporters:** They act as substrates for major efflux and uptake transporters, including P-glycoprotein and OATP1B1/3 (organic anion-transporting polypeptides), making them susceptible to various drug-drug interactions. 
*   **Pharmacokinetic Boosting:** In some regimens, ritonavir—an HIV protease inhibitor—is added to the combination. Ritonavir acts as a potent inhibitor of CYP3A4 to intentionally delay the metabolism of the primary HCV protease inhibitor, thereby enhancing its systemic effects.

### Adverse Effects & Contraindications
While generally well-tolerated in patients with preserved liver function, this class carries severe risks in patients with advanced liver disease:
*   **Hepatotoxicity:** Higher systemic exposures to these agents significantly increase the potential for severe [[Alcohol Toxicity|hepatotoxicity]] and liver failure. 
*   **Hepatic Impairment Dynamics:** In patients with hepatic impairment, blood concentrations of these drugs can skyrocket. For instance, voxilaprevir exposures increase by 299% in patients with moderate hepatic impairment and by up to 500% in those with severe hepatic impairment. 
*   **Absolute Contraindication:** Because of the heightened exposure and toxicity risk, it is a strict **class effect** that HCV NS3 protease inhibitors must **not** be used in patients with decompensated cirrhosis. 

> **Mnemonic for Contraindication:**
> **"Never give a PREVIR to a failing LIVER."** (Avoid all "-previr" drugs in patients with decompensated cirrhosis).

### Summary Table of Selected NS3/4A Inhibitors

| Drug Name | Common Co-formulation | Primary Route of Excretion | Key Pharmacokinetic Notes |
| :--- | :--- | :--- | :--- |
| **Voxilaprevir** | Sofosbuvir / Velpatasvir | Fecal (94%) | Exposure increases 500% in severe hepatic impairment; avoid in decompensated cirrhosis. |
| **Grazoprevir** | Elbasvir | Fecal (>90%) | Substrate of CYP3A, P-glycoprotein, and OATP1B1/3. |
| **Paritaprevir** | Ombitasvir / Ritonavir | Fecal | Relies on ritonavir to delay metabolism and enhance effect. |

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
