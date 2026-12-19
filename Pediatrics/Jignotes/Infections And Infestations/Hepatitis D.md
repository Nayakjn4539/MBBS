---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 208
---

# Hepatitis D

### Hepatitis D (Delta Hepatitis)

**Etiology and Pathogenesis**
Hepatitis D is caused by the Hepatitis D virus (HDV). A unique characteristic of this virus is that it is a defective virus that occurs *only* in conjunction with a Hepatitis B infection (HBV). It relies on the HBV surface antigen to replicate and infect [[Bilirubin Metabolism|hepatocytes]].

**Transmission**
*   **Primary Routes:** Infection is spread primarily through infected [[blood]] and via sexual transmission.
*   **Risk Factors:** Similar to HBV, requiring strict blood precautions for safe handling and prevention.

**Clinical Features and Complications**
*   In general, HDV infection does not have specific clinical features to distinguish it from an ordinary [[Hepatitis B|HBV infection]].
*   Testing for Hepatitis D is highly recommended in any child presenting with chronic HBV combined with unusually severe [[Chronic Liver Disease|liver disease]].
*   Concurrent infection with Hepatitis D virus and Hepatitis B virus makes progression to a chronic hepatitis B infection much more likely and typically more severe.
*   **Major Complications:**
    *   Chronic carriage
    *   Cirrhosis
    *   [[Hepatocellular carcinoma]]
    *   Fulminant hepatic failure

> [!warning] Diagram Alert
> flowchart showing the relationship between HBV and HDV infection (coinfection vs superinfection) and progression to severe complications like cirrhosis and fulminant hepatic failure

**Diagnosis**
*   Diagnostic testing for HDV infection should be initiated in patients known to have Hepatitis B who exhibit a rapidly deteriorating clinical course, severe hepatitis, or signs of liver failure.

**Treatment**
*   Several antiviral drugs have been studied for the management of Delta hepatitis.
*   The only medical treatment that has demonstrated a documented beneficial effect is [[Interferon alpha]] (IFN-a). 

**Prevention**
*   There is no specific passive or active immunisation available directly against HDV infection.
*   **Primary Prevention:** Because HDV strictly requires HBV to survive, primary prevention relies entirely on the Hepatitis B immunization. By preventing HBV, HDV is effectively prevented.
*   Strict adherence to blood precautions in healthcare settings and at-risk populations is also essential to prevent transmission.

**Mnemonic for Hepatitis D:**
**D**efective virus: Requires HBV envelope.
**D**ependent: Always seen concurrently with Hep B.
**D**estructive: Leads to more severe liver disease, cirrhosis, and fulminant hepatic failure.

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
