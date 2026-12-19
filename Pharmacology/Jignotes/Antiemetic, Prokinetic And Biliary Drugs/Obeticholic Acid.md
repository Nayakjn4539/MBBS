---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 824
---
# Obeticholic Acid
**Overview of Obeticholic Acid**
Obeticholic acid (OCA) is a semi-synthetic bile acid analogue. It belongs to the class of biliary and gastrointestinal drugs and acts as a potent, highly selective agonist of the farnesoid X receptor (FXR). 

**Mechanism of Action**
*   **FXR Activation:** Obeticholic acid binds to and activates the farnesoid X receptor (FXR), a nuclear receptor abundantly expressed in the liver and the intestines.
*   **Bile Acid Regulation:** Activation of FXR regulates bile acid homeostasis. It suppresses the *de novo* synthesis of bile acids from cholesterol by inhibiting the rate-limiting enzyme CYP7A1. 
*   **Bile Efflux:** It stimulates the expression of transport proteins that actively pump bile acids out of the hepatocytes into the biliary tract, preventing the toxic accumulation of bile acids in the liver.
*   **Anti-fibrotic and Anti-inflammatory:** Downstream effects of FXR activation also include reducing hepatic inflammation and decreasing the progression of liver fibrosis.

**Clinical Indications**
*   **Primary Biliary Cholangitis (PBC):** Obeticholic acid is primarily indicated for the treatment of PBC. It is typically used in combination with ursodeoxycholic acid (UDCA) in adults who have an inadequate response to UDCA alone, or as a monotherapy in patients who cannot tolerate UDCA.

**Pharmacokinetics**
*   Obeticholic acid is administered orally.
*   It undergoes extensive enterohepatic circulation. In the liver, it is conjugated with glycine or taurine, secreted into bile, and subsequently reabsorbed in the intestines. 
*   It is primarily excreted in the feces.

**Adverse Effects and Precautions**
*   **Pruritus (Severe Itching):** This is the most common adverse effect. It is dose-dependent and can be severe enough to require dose reduction, discontinuation, or symptomatic treatment with bile-acid binding resins (like cholestyramine).
*   **Hepatotoxicity and Hepatic Decompensation:** OCA carries a major warning for patients with advanced liver disease. It can cause hepatic decompensation or liver failure in patients with primary biliary cholangitis who have moderate or severe hepatic impairment (Child-Pugh Class B or C) if dosed incorrectly, and its use is typically contraindicated or strictly limited in advanced cirrhosis.
*   **Lipid Abnormalities:** Treatment can lead to a reduction in high-density lipoprotein (HDL) cholesterol.
*   **Fatigue and Gastrointestinal distress:** Symptoms like abdominal pain, nausea, and extreme fatigue are also commonly reported.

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
