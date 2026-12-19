---
status: pending
tags: []
subject: Obstetrics
topic: Multiple Pregnancy
up: 119
---

# Management During Pregnancy and Labor

### Antenatal Management of Multiple Pregnancy

**Diet and Nutritional Support**
*   **Increased Caloric Intake:** There is an increased requirement for total dietary calories and proteins. An additional 300 kcal/day above that required for a normal singleton gestation (or 600 kcal more than the nonpregnant state) is needed. The daily recommended increased caloric intake is 40–45 kcal/kg/day.
*   **Weight Gain:** For women with a normal body mass index (BMI), the recommended weight gain is 37 to 54 lbs.
*   **Micronutrient Supplementation:** 
    *   Iron requirements are significantly increased to 60–100 mg/day to prevent [[Definition and Classification of Anemia|anemia]].
    *   [[Folic Acid|Folic acid]] supplementation should be increased to 1 mg/day.
    *   Additional supplementation of [[calcium]], [[magnesium]], zinc, and vitamins C, D, and E is also recommended.

**Antenatal Care and Monitoring**
*   **Frequent Visits:** Closer antenatal supervision is required due to the exaggerated physiological changes and higher complication rates associated with multifetal pregnancies.
*   **Maternal Surveillance:** Vigilant monitoring for maternal complications such as pregnancy-induced hypertension (PIH), [[preeclampsia]], and anemia, which have a higher prevalence in multiple gestations.
*   **Prevention of Preterm Labor:** Women must be educated about the signs of [[preterm labor]], as multiple pregnancies frequently result in premature delivery.

**Ultrasonographic Surveillance**
[[Ultrasonography]] is the cornerstone for monitoring multifetal gestations and should be used to obtain the following information:
*   **Confirmation and Dating:** Early confirmation of diagnosis, viability, and accurate pregnancy dating.
*   **Chorionicity Assessment:** Determining chorionicity is vital (e.g., identifying the lambda sign or twin peak sign) to assess the risk of specific placental complications.
*   **Growth Monitoring:** Serial fetal growth monitoring every 3–4 weeks to detect intrauterine growth restriction (IUGR) or discordant growth.
*   **Anomaly Screening:** Detailed scans for congenital fetal anomalies.
*   **Doppler Studies:** Essential for detecting and monitoring twin-to-twin transfusion syndrome (TTTS).

**Management of Specific Complications**
*   **Twin-to-Twin Transfusion Syndrome (TTTS):** Managed through repeated amniocentesis to control [[polyhydramnios]] in the recipient twin, septostomy, laser photocoagulation to interrupt anastomotic vessels on the chorionic plate, or selective reduction if the survival of both fetuses is severely compromised.
*   **Fetal Anomalies:** If one fetus is severely anomalous, selective termination (feticide) may be considered. This should ideally be performed only in multichorionic pregnancies to avoid jeopardizing the surviving fetus.

---

### Management During Labor (Intrapartum Care)

**Preparations for Delivery**
*   **Multidisciplinary Team:** Delivery must take place in an equipped institution. An experienced obstetrician, an anesthesiologist, and at least two pediatricians (one for each fetus) well-versed in neonatal resuscitation should be present.
*   **Intravenous Access:** Secure a large-bore intravenous cannula early in active labor. Cross-matched blood should be available due to the high risk of [[postpartum hemorrhage]].
*   **Fetal Monitoring:** Continuous electronic fetal monitoring (EFM) for both fetuses is recommended throughout labor.
*   **Presentation Assessment:** Fetal positions and presentations should be confirmed sonographically upon admission to the labor ward.

**Mode of Delivery Based on Fetal Presentation**
*   **Cephalic–Cephalic:** Delivery can usually be accomplished via the vaginal route.
*   **First Twin Non-cephalic:** A [[cesarean section]] is the most appropriate method of delivery for both twins.
*   **First Twin Cephalic, Second Twin Non-cephalic:** The optimal route remains somewhat controversial. Vaginal delivery of the non-vertex second twin is generally considered safe and reasonable if the estimated fetal weight (EFW) is greater than 1,500 g. If the EFW is less than 1,500 g, vaginal delivery may still be attempted based on specific clinical circumstances.

**Conduct of the First Stage of Labor**
*   The progress of labor (cervical dilatation and fetal descent) must be closely monitored and plotted on a [[partograph]].
*   If uterine contractions become inadequate, labor can be safely augmented using an oxytocin infusion. 

**Delivery of the First Twin**
*   The delivery of the first twin is conducted as it would be for a singleton pregnancy.
*   Immediately after the birth of the first twin, the umbilical cord is clamped and cut.
*   **Crucial Precaution:** Do *not* administer routine intravenous oxytocics (like methylergometrine) at this stage, as it can cause tetanic uterine contractions, leading to fetal distress or entrapment of the second twin. 

**Management and Delivery of the Second Twin**
*   **Assessment:** Immediately palpate the abdomen to determine the lie and presentation of the second twin, and ascertain the fetal heart rate.
*   **Longitudinal Lie:** If the second twin is in a cephalic or breech presentation and the presenting part is engaged, perform an amniotomy (low rupture of the membranes).
*   **Uterine Inertia:** If uterine contractions do not resume shortly after the first delivery, an oxytocin infusion should be started or restarted to facilitate the expulsion of the second twin.
*   **Transverse Lie:** If the second twin is in a transverse lie, an external cephalic version may be attempted. If unsuccessful or contraindicated, an internal podalic version followed by a breech extraction can be performed under anesthesia.
*   **Emergency Intervention:** If the second twin experiences fetal distress, cord prolapse, or if vaginal delivery fails, an emergency cesarean section must be performed immediately.

**Conduct of the Third Stage of Labor**
*   **Active Management:** The risk of postpartum hemorrhage (PPH) is significantly elevated due to the overdistension of the uterus. Active management of the third stage of labor is mandatory.
*   Administer an intravenous [[oxytocin]] infusion or other uterotonic agents immediately after the delivery of the second twin to ensure firm uterine contraction and hemostasis.

> [!warning] Diagram Alert
> Algorithm showing the mode of delivery decision tree based on the presentation of Twin A and Twin B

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
