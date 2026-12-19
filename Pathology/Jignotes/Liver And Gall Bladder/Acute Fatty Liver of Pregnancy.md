---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 652
---

# Acute Fatty Liver of Pregnancy

Please note that the specific condition "Acute Fatty Liver of Pregnancy" (AFLP) is not discussed in the provided sources. The following comprehensive response draws on external medical knowledge to fully answer your query. You may want to independently verify this information.

### Acute Fatty Liver of Pregnancy (AFLP)

**Overview and Definition**
Acute Fatty Liver of Pregnancy (AFLP) is a rare, life-threatening maternal illness characterized by the rapid onset of microvesicular fatty infiltration of hepatocytes, leading to acute liver failure. It typically manifests in the third trimester of pregnancy (usually between 30 and 38 weeks of gestation) or the early postpartum period.

**Etiopathogenesis**
*   **Genetic Basis:** AFLP is strongly associated with inherited autosomal recessive defects in mitochondrial fatty acid beta-oxidation. The most common mutation involves the **long-chain 3-hydroxyacyl-CoA dehydrogenase (LCHAD)** gene.
*   **Maternal-Fetal Interaction:** The condition usually arises when the fetus is homozygous for the LCHAD mutation, while the mother is heterozygous. Because the fetus lacks the enzyme to properly oxidize long-chain fatty acids, these unmetabolized fatty acids accumulate and are shunted across the placenta into the maternal circulation.
*   **Hepatocyte Overload:** The maternal liver—already stressed by the metabolic demands of pregnancy and possessing reduced oxidative capacity due to the mother's heterozygous genetic state—becomes overwhelmed. This leads to the accumulation of toxic fatty acid metabolites within the maternal hepatocytes, resulting in mitochondrial dysfunction and microvesicular steatosis.

**Clinical Features**
*   **Symptoms:** Initial symptoms are often non-specific and include nausea, vomiting, anorexia, malaise, and right upper quadrant (RUQ) or epigastric abdominal pain.
*   **Progression:** If not promptly recognized, it can rapidly progress to fulminant hepatic failure. Patients may develop jaundice, hepatic encephalopathy (altered mental status), bleeding diatheses, and acute renal failure.
*   **Associated Conditions:** Polydipsia and polyuria (transient diabetes insipidus) are occasionally observed.

**Laboratory Findings**
*   **Liver Enzymes:** Moderate to marked elevation of serum aminotransferases (AST and ALT), though usually less elevated than in acute viral hepatitis.
*   **Bilirubin:** Elevated serum conjugated and unconjugated bilirubin.
*   **Coagulopathy:** Prolonged prothrombin time (PT) and activated partial thromboplastin time (aPTT), with decreased fibrinogen. Disseminated intravascular coagulation (DIC) frequently occurs.
*   **Metabolic Derangements:** Profound **hypoglycemia** (a hallmark of liver failure and impaired gluconeogenesis), hyperammonemia, and lactic acidosis.
*   **Hematology:** Leukocytosis and varying degrees of thrombocytopenia.

**Pathology and Morphology**
*   **Gross Appearance:** The liver may appear grossly yellow, pale, and greasy due to the diffuse fat accumulation. Unlike in chronic macrovesicular steatosis where the liver is enlarged, the liver in AFLP is typically small and shrunken, reflecting acute failure and a lack of chronic fat storage.
*   **Microscopic Features:**
    *   **Microvesicular Steatosis:** The classic histological hallmark is the presence of numerous small lipid vacuoles within the cytoplasm of hepatocytes. These vacuoles surround the nucleus but *do not* displace it to the periphery (in contrast to the macrovesicular steatosis seen in alcoholic liver disease or obesity, where a single large fat droplet pushes the nucleus to the cell edge).
    *   **Zonal Distribution:** The steatosis prominently involves **Zone 3** (the centrilobular region) and typically spares the periportal areas (Zone 1).
    *   **Inflammation and Necrosis:** Unlike viral hepatitis, AFLP typically shows minimal hepatocellular necrosis and very sparse inflammatory infiltrates.
    *   **Special Stains:** Because fat is dissolved during standard tissue processing with alcohol and xylene (for H&E staining), the cells are left with a pale, foamy, or "spongy" appearance. To definitively demonstrate the lipid, fresh frozen sections must be used with special fat stains, such as **Oil Red O** or **Sudan Black B**.

**Differential Diagnosis**
AFLP must be distinguished from other liver disorders associated with pregnancy, including:
*   **HELLP Syndrome:** (Hemolysis, Elevated Liver enzymes, Low Platelets). Often coexists with preeclampsia.
*   **Severe Preeclampsia/Eclampsia:** Characterized primarily by hypertension, proteinuria, and potential seizures.
*   **Acute Viral Hepatitis:** Features much higher transaminase levels and prominent lobular necrosis/inflammation on biopsy.
*   **Intrahepatic Cholestasis of Pregnancy:** Presents primarily with severe pruritus and elevated serum bile acids, lacking the profound liver failure seen in AFLP.

**Management and Prognosis**
*   **Delivery:** The definitive treatment is the prompt delivery of the fetus, regardless of gestational age.
*   **Supportive Care:** Intensive maternal supportive care in an ICU setting to manage hypoglycemia, coagulopathy, and renal dysfunction.
*   **Outcome:** With early recognition and immediate delivery, the maternal liver typically recovers completely postpartum without long-term sequelae. A delay in diagnosis carries a high mortality rate for both mother and fetus.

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
