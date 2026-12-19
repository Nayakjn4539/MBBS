---
status: pending
tags: []
subject: Pediatrics
topic: Newborn Care
up: 154
---

# Hepatitis B infection in mother

### **Effects of Maternal Hepatitis B Infection in Foetus and Neonates**

**Transmission and Pathogenesis**
*   The primary route of acquiring Hepatitis B virus (HBV) in neonates is through vertical transmission (mother-to-child), which most commonly occurs during the intrapartum period (delivery).
*   Infants born to mothers who are seropositive for [[Hepatitis B|HBsAg]] (Hepatitis B surface antigen) are at an extremely high risk of acquiring the infection.
*   The risk of developing a chronic Hepatitis B infection is very high (>90%) for infants who are infected at birth or during the first year of life. 

**Clinical Manifestations in the Neonate**
*   Most instances of acute HBV infection in neonates and young infants are clinically asymptomatic.
*   When symptomatic, the infant may develop a prodrome consisting of malaise, fatigue, nausea, and low-grade fever. 
*   Papular acrodermatitis of childhood may be the major or sole clinical manifestation of HBV in infants and young children. 
*   Clinical hepatitis can present with [[jaundice]], pruritus, nausea, vomiting, and mild [[Chronic Liver Disease|hepatomegaly]]. 
*   In rare cases, infants may develop fulminant hepatitis, characterized by typical features of [[Clotting Factors|coagulopathy]] and [[Urea Cycle|encephalopathy]].

**Long-Term Complications**
If the neonatal immune system fails to clear the virus, it results in a chronic infection characterized by the following severe complications:
*   Chronic carriage.
*   Chronic active hepatitis.
*   Cirrhosis.
*   [[Hepatocellular carcinoma]] (greatly increased risk in chronic cases).

> **Mnemonic:** To remember the major complications of neonatal Hepatitis B infection, remember the **4 C's**:
> *   **C**hronic carriage
> *   **C**hronic hepatitis
> *   **C**irrhosis
> *   **C**arcinoma (Hepatocellular)

**Diagnosis and Serologic Markers**
Diagnosis is made through specific serological testing to identify the presence of the virus and the phase of the infection.

| Diagnostic Marker | Clinical Significance |
| :--- | :--- |
| **HBsAg** | Indicates active infection; persistence for >6 months defines chronic HBV infection. |
| **IgM anti-HBc** | Used alongside HBsAg to confirm the diagnosis of an acute HBV infection. |
| **[[Hepatitis B\|HBeAg]]** | Its persistence indicates ongoing, active viral replication. |
| **Anti-HBs** | Tested alongside HBsAg to identify past resolved infection or evidence of successful previous immunization. |

> [!warning] Diagram Alert
> flowchart showing the screening, diagnosis, and management steps for a neonate born to a hepatitis b positive mother

**Prevention and Management**
*   **Antenatal Screening:** It is imperative to screen at-risk mothers during pregnancy to detect HBsAg positivity. 
*   **Neonatal Immunization:** The most critical preventive measure is administering the first dose of the [[Hepatitis B vaccine]] to the neonate within 24 hours of birth. This is highly effective in protecting the baby from maternal infection transmitted during delivery.
*   **Treatment of Infection:** For children who develop the infection, antiviral treatments such as [[interferon alpha]] and [[lamivudine]] have been utilized to manage the disease. 
*   **Follow-up Testing:** Because the virus has a long incubation period (90–120 days), initial testing might yield false-negative results. It is strongly recommended to repeat serologic evaluation at 6 months of age for infants born to infected mothers to accurately assess for chronic HBV infection.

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
