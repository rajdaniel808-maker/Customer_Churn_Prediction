import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge
import joblib
import os
import sys

# Add project root to Python's module search path
project_root = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

sys.path.insert(0, project_root)



model_path = os.path.join(
    os.path.dirname(__file__),
    "..",
    "models",
    "churn_pipeline.pkl"
)

churn_pipeline = joblib.load(model_path)

df = pd.read_csv("C:\\Users\\DELL\\Documents\\Projects\\Customer_Churn_Prediction\\data\\processed\\cleaned_data.csv")

#Calculate Dashboard Metrics

total_customers = len(df)

churned_customers = (df["Churn"] == "Yes").sum()

churn_rate = (churned_customers/total_customers)*100

retention_rate = 100 - churn_rate


#Page Configuration
st.set_page_config(
    page_title="ChurnGuard",
    page_icon="🛡️",
    layout="wide"
)



# Center the logo
logo_col1, logo_col2, logo_col3 = st.sidebar.columns([1, 2, 1])

with logo_col2:
    st.image("churnguard_logo.png", width=90)


# Center and enlarge the ChurnGuard name
st.sidebar.markdown("""
    <h1 style="
        text-align: center;
        color: white;
        font-size: 35px;
        margin-top: -40px;   
    ">
        ChurnGuard
    </h1>
""", unsafe_allow_html=True)

# Center the caption and make it white
st.sidebar.markdown("""
    <p style="
        text-align: center;
        color: white;
        font-size: 18px;
        margin-top: -10px;
    ">
        Customer Churn<br>Prediction System
    </p>
""", unsafe_allow_html=True)
st.markdown("""
    <style>
        header[data-testid="stHeader"] {
            display: none;
        }

        div[data-testid="stToolbar"] {
            display: none;
        }

        /* Sidebar background */
              [data-testid="stSidebar"] {
                        background-color: #102041;
                 }

        /* Sidebar text */
                 [data-testid="stSidebar"] * {
                               color: #FFFFFF;
                            
                    }
         /* Selected navigation option */
                    [data-testid="stSidebar"] [aria-checked="true"] {
                                    background-color: #1562D6;
                                    border-radius: 8px;
                         }
        /* Navigation menu spacing */
[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 12px;
}

/* Navigation font size */
[data-testid="stSidebar"] [role="radiogroup"] label,
[data-testid="stSidebar"] [role="radiogroup"] label * {
    font-size: 21px !important;
    font-weight: 1000 !important;
}
/* Hide radio circles completely */
[data-testid="stSidebar"] [role="radiogroup"] label > div:first-child {
    display: none !important;
}

/* Keep navigation text and icons visible */
[data-testid="stSidebar"] [role="radiogroup"] label {
    display: flex;
    align-items: center;
    gap: 10px;
}
/* Reduce space between sidebar and main content */
[data-testid="stMainBlockContainer"] {
    padding-left: 2rem;
    padding-right: 2rem;
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 0 !important;
}

/* Move the sidebar logo upwards */
[data-testid="stSidebar"] [data-testid="stImage"] {
    margin-top: -55px !important;
}
/* All navigation options */
[data-testid="stSidebar"] [role="radiogroup"] label {
    background-color: transparent;
    color: white;
    padding: 12px;
    border-radius: 8px;
    transition: background-color 0.2s ease;
}

/* Selected navigation option */
[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background-color: #1562D6;
    color: white;
}
    </style>
""", unsafe_allow_html=True)

st.markdown("""
<style>

.block-container{
      padding-top:0.5rem;

      }
.kpi-card {
    padding: 20px;
    border-radius: 14px;
    min-height: 110px;
    display: flex;
    align-items: center;
    gap: 15px;
    border: 1px solid #e5e7eb;
}

.kpi-icon {
    width: 70px;
    height: 75px;
    border-radius: 14px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 30px;
    flex-shrink: 0;
}

.kpi-label {
    font-size: 25px;
    color: black;
    font-weight: bold;
}

.kpi-value {
    font-size: 27px;
    font-weight: 700;
    color: #172554;
}

.blue-card { background: #eff6ff; }
.pink-card { background: #fff1f2; }
.green-card { background: #ecfdf5; }
.purple-card { background: #f5f3ff; }

.blue-icon { background: #dbeafe; }
.pink-icon { background: #ffe4e6; }
.green-icon { background: #d1fae5; }
.purple-icon { background: #ede9fe; }




.mpkpi-card {
    padding: 20px;
    border-radius: 14px;
    min-height: 110px;
    display: flex;
    align-items: center;
    gap: 15px;
    border: 1px solid #e5e7eb;
}

.mpkpi-icon {
    width: 70px;
    height: 75px;
    border-radius: 14px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 30px;
    flex-shrink: 0;
}

.mpkpi-label {
    font-size: 25px;
    color: black;
    font-weight: bold;
}

.mpkpi-value {
    font-size: 27px;
    font-weight: 700;
    color: #172554;
}

.bluemp-card { background: #eff6ff; }
.greenmp-card { background: #fff1f2; }
.redmp-card { background: #ecfdf5; }
.yellow-card { background: #f5f3ff; }
.lightgreymp-card{background: DBEAFE;}

.purplemp-icon { background: #dbeafe; }
.greenmp-icon { background: #ffe4e6; }
.redmp-icon { background: #d1fae5; }
.yellowmp-icon { background: #ede9fe; }
.lightgreymp-icon{background: #FFF5F7;}


</style>
""", unsafe_allow_html=True)
    
#Navigation

page = st.sidebar.radio("MENU",["🏠Dashboard","👤Predict Churn","📊Model Performance"],label_visibility="collapsed")
st.sidebar.markdown("""<br><br><br><br><br><br><br><br><br><br>""",unsafe_allow_html=True)

# Sidebar footer divider
st.sidebar.markdown("---")

# Center the footer image
footer_col1, footer_col2, footer_col3 = st.sidebar.columns([1, 2, 1])
with footer_col2:
    st.image("churnguard_sidebar_footer.png", width=65)

# Footer caption
st.sidebar.markdown("""
    <div style="
        text-align: center;
        color: white;
        font-size: 25px;
        font-weight: 1000;
        margin-top: 5px;
    ">
        Smarter Insights.<br>
        Lower Churn.
    </div>
""", unsafe_allow_html=True)

if page == "🏠Dashboard":
    st.title("📊 Welcome to ChurnGuard!")
    st.subheader("Analyze Predict and Reduce Customer Churn")
    
    col1,col2,col3,col4 = st.columns(4)

 
    cards = [
          ("👥", "Total Customers", f"{total_customers:,}", "blue-card", "blue-icon"),
          ("🚪", "Churn Rate", f"{churn_rate:.2f}%", "pink-card", "pink-icon"),
          ("✅", "Retention Rate", f"{retention_rate:.2f}%", "green-card", "green-icon"),
          ("📈", "Model Accuracy", "79.46%", "purple-card", "purple-icon")
            ]

    for col, card in zip([col1, col2, col3, col4], cards):
       icon, label, value, card_color, icon_color = card

       with col:
          st.markdown(f"""
          <div class="kpi-card {card_color}">
            <div class="kpi-icon {icon_color}">{icon}</div>
            <div>
                <div class="kpi-label">{label}</div>
                <div class="kpi-value">{value}</div>
            </div>
          </div>
          """, unsafe_allow_html=True)
        
    st.markdown("---")

    col_d_1,col_d_2, = st.columns(2)
    ## Churn Distribution PieChart
    with col_d_1:
        with st.container(border=True):
          st.markdown('<div class="chart-card">',unsafe_allow_html=True)
          st.subheader("📊Customer Churn Distribution")

          churn_counts = df["Churn"].value_counts()

          fig,ax = plt.subplots(figsize=(4,4))

          ax.pie(
                 churn_counts,
                 labels=None,
                 autopct="%1.1f%%",
                 startangle=180,
                 colors=["#2563eb","#f97316"],
                 wedgeprops={"width":0.5,"edgecolor":"white"},
                 textprops={"color": "white", "weight": "bold","fontsize":14},
                 pctdistance=0.8
                 )

          ax.legend(
                       ["Stayed(No)","Churned(Yes)"],
                       title="Customer Status",
                       loc="center left",
                       bbox_to_anchor=(1,0.5)
                     )

          ax.axis("equal")
          fig.patch.set_alpha(0)
          ax.set_facecolor("none")
        
          st.pyplot(fig,use_container_width=True)
          plt.close(fig)
        
          st.markdown('</div>',unsafe_allow_html=True)
        
    ## BarChart for Churn by Contract Type
    with col_d_2:
        with st.container(border=True):
           st.markdown('<div class="chart-card">',unsafe_allow_html=True)
           st.subheader("📈Churn by Contract Type")

           df["ChurnFlag"] = (df["Churn"] == "Yes").astype(int)

           contract_churn = (df.groupby("Contract")["ChurnFlag"].mean() * 100)

           figct,axct = plt.subplots(figsize=(4,2.15))
           #Adjusts chart position and height
           axct.set_position([0.12, 0.28, 0.83, 0.20])

           contract_churn.plot( 
                           kind="bar",
                           ax=axct,
                           color="#2563eb",
                           width=0.55
                               )
           axct.set_xlabel("Contract Type")
           axct.set_ylabel("Churn Rate(%)")
           axct.set_ylim(0,100)
           axct.set_xticklabels(["Month-to-Month","One Year","Two Year"], rotation=0)

           axct.grid(axis="y",alpha=0.3)
           axct.set_axisbelow(True)

           figct.patch.set_alpha(0)
           axct.set_facecolor("none")

        
           plt.tight_layout()
           st.pyplot(figct,use_container_width=True)
           plt.close(figct)

        
           st.markdown('</div>',unsafe_allow_html=True)

    st.markdown("---")

    col1ck,col2ck = st.columns([1.5,1])
    with col1ck:
      with st.container(border=True):
         st.subheader("🌟Top Churn Reasons")
         # Create ranges for numerical columns

         df["MonthlyChargesGroup"] = pd.cut(
                                  df["MonthlyCharges"],
                                  bins=[0, 30, 60, 90, 120],
                                  labels=["0-30", "30-60", "60-90", "90-120"]
                                  )

         df["TenureGroup"] = pd.cut(
                               df["tenure"],
                               bins=[-1, 12, 24, 48, 72],
                               labels=["0-12 Months", "13-24 Months","25-48 Months", "49-72 Months"]
                             )
         factors = {"Contract":"Contract",
                          "MonthlyCharges":"MonthlyChargesGroup",
                          "Tenure":"TenureGroup",
                          "InternetService":"InternetService",
                          "PaymentMethod":"PaymentMethod"
                        }
         factor_results = {}
         for factor_name,column in factors.items():
             churn_rates = (df.groupby(column)["ChurnFlag"].mean()*100)


             highest_category = churn_rates.idxmax()
             highest_rate = churn_rates.max()

             factor_results[f"{factor_name}:{highest_category}"] = highest_rate
         factor_series = pd.Series(factor_results).sort_values()

         fig,ax = plt.subplots(figsize=(6,3))

         factor_series.plot(kind="barh",ax=ax,color="royalblue")

         ax.set_xlabel("Churn Rate(%)")
         ax.set_ylabel("Factor and Highest-Risk Category")
         ax.set_xlim(0,100)
         ax.grid(axis="x",alpha=0.3)
         ax.bar_label(
                     ax.containers[0],
                     fmt="%.1f%%",
                     padding=4
                       )


         plt.tight_layout()
         st.pyplot(fig)
         plt.close(fig)
    
    with col2ck:
        with st.container(border=True):

           st.subheader("💡 Key Insights")

           overall_churn = df["ChurnFlag"].mean()*100

           tenure_churn = (df.groupby("TenureGroup",observed=True)["ChurnFlag"].mean()*100)

           highest_tenure = tenure_churn.idxmax()
           highest_tenure_rate = tenure_churn.max()

           highest_contract = contract_churn.idxmax()
           highest_contract_rate = contract_churn.max()

           st.info(f"✅Overall churn rate: {overall_churn:.2f}%")
           st.info(f"✅Highest churn tenure: {highest_tenure} ({highest_tenure_rate:.2f}%)")
           st.info(f"✅Highest churn contract: {highest_contract} ({highest_contract_rate:.2f}%)")
       

elif page == "👤Predict Churn":

    st.title("🔮 Predict Customer Churn")
    st.caption("Enter customer details to estimate the likelihood of churn.")

    st.markdown("---")

    st.subheader("👤 Customer Information")

    col1, col2 = st.columns(2)

    # LEFT COLUMN
    with col1:

        gender = st.selectbox("Gender", ["Male", "Female"])

        senior_citizen = st.selectbox("Senior Citizen", ["No", "Yes"])

        partner = st.selectbox("Partner", ["No", "Yes"])

        dependents = st.selectbox("Dependents", ["No", "Yes"])

        tenure = st.number_input(
            "Tenure (Months)",
            min_value=0,
            max_value=72,
            value=12
        )

        phone_service = st.selectbox("Phone Service", ["Yes", "No"])

        multiple_lines = st.selectbox(
            "Multiple Lines",
            ["No", "Yes", "No phone service"]
        )

        internet_service = st.selectbox(
            "Internet Service",
            ["DSL", "Fiber optic", "No"]
        )

        online_security = st.selectbox(
            "Online Security",
            ["Yes", "No", "No internet service"]
        )
        monthly_charges = st.number_input(
        "Monthly Charges ($)",
        min_value=0.0,
        value=50.0,
        step=1.0
             )

    # RIGHT COLUMN
    with col2:

        online_backup = st.selectbox(
            "Online Backup",
            ["Yes", "No", "No internet service"]
        )

        device_protection = st.selectbox(
            "Device Protection",
            ["Yes", "No", "No internet service"]
        )

        tech_support = st.selectbox(
            "Tech Support",
            ["Yes", "No", "No internet service"]
        )

        streaming_tv = st.selectbox(
            "Streaming TV",
            ["Yes", "No", "No internet service"]
        )

        streaming_movies = st.selectbox(
            "Streaming Movies",
            ["Yes", "No", "No internet service"]
        )

        contract = st.selectbox(
            "Contract",
            ["Month-to-month", "One year", "Two year"]
        )

        paperless_billing = st.selectbox(
            "Paperless Billing",
            ["Yes", "No"]
        )

        payment_method = st.selectbox(
            "Payment Method",
            [
                "Electronic check",
                "Mailed check",
                "Bank transfer (automatic)",
                "Credit card (automatic)"
            ]
        )

        monthly_charges = st.number_input(
            "Monthly Charges",
            min_value=0.0,
            value=50.0
        )

        total_charges = st.number_input(
            "Total Charges",
            min_value=0.0,
            value=600.0
        )
    st.markdown("<br>",unsafe_allow_html=True)

    if st.button("Predict Churn", use_container_width=True):

       customer_data = pd.DataFrame({
             "gender": [gender],
             "SeniorCitizen": [1 if senior_citizen == "Yes" else 0],
             "Partner": [partner],
             "Dependents": [dependents],
             "tenure": [tenure],
             "PhoneService": [phone_service],
             "MultipleLines": [multiple_lines],
             "InternetService": [internet_service],
             "OnlineSecurity": [online_security],
             "OnlineBackup": [online_backup],
             "DeviceProtection": [device_protection],
             "TechSupport": [tech_support],
             "StreamingTV": [streaming_tv],
             "StreamingMovies": [streaming_movies],
             "Contract": [contract],
             "PaperlessBilling": [paperless_billing],
             "PaymentMethod": [payment_method],
             "MonthlyCharges": [monthly_charges],
             "TotalCharges": [total_charges]
                } )

       st.subheader("Customer Input Preview")
       st.dataframe(customer_data)
        # Generate prediction
       prediction = churn_pipeline.predict(customer_data)[0]

       # Calculate churn probability
       probabilities = churn_pipeline.predict_proba(customer_data)[0]

       # Find the probability belonging to "Yes"
       yes_index = list(churn_pipeline.classes_).index("Yes")
       churn_probability = probabilities[yes_index] * 100

       st.markdown("---")
       with st.container(key="prediction_result"):
           result_col1, result_col2, result_col3 = st.columns([1.5, 0.8, 0.9])
          

           with result_col1:

               st.markdown("### ✅ Prediction Result")

               st.markdown( f"### Churn Probability: **{churn_probability:.2f}%**")

               if prediction == "Yes":
                   st.error("⚠️ Customer is likely to CHURN")
                   st.markdown("""
                          <style>
                            .st-key-prediction_result {
                                                       background-color: #FEECEC;
                                                       border: 1px solid #F5B7B7;
                                                       border-radius: 16px;
                                                       padding: 20px;
                                                       margin-top: 15px;
                                                      }
                          </style>
                                             """, unsafe_allow_html=True)
               else:
                    st.markdown("""
                          <style>
                            .st-key-prediction_result {
                                                       background-color: #F0FDF4;
                                                       border: 1px solid #BBF7D0;
                                                       border-radius: 16px;
                                                       padding: 20px;
                                                       margin-top: 15px;
                                                      }
                          </style>
                                             """, unsafe_allow_html=True)
                    st.success("✅ Customer is likely to STAY")

           with result_col2:
                #Speedometer Gauge
                fig_gauge, ax_gauge = plt.subplots(figsize=(4, 2.5))
                #Background semicircle
                background = Wedge( (0,0),1,0,180,width=0.22,facecolor="#E5E7EB")
                ax_gauge.add_patch(background)

                #Blue Progress Semicircle
                progress_angle = churn_probability*1.8
                progress = Wedge((0,0),1,180 - progress_angle,180,width=0.22,facecolor="#2563EB")

                ax_gauge.add_patch(progress)
                # Scale labels
                ax_gauge.text(
                            -0.90, -0.08, "0",
                             ha="center",
                             va="top",
                             fontsize=11
                              )

                ax_gauge.text(
                          0.90, -0.08, "100",
                          ha="center",
                          va="top",
                          fontsize=11
                           )
                #Display Percentage
                ax_gauge.text(
                             0, 0.15,
                             f"{churn_probability:.1f}%",
                             ha="center",
                             va="center",
                             fontsize=22,
                             fontweight="bold"
                              )
               
                #Hide the bottom half
                ax_gauge.set_xlim(-1.15,1.15)
                ax_gauge.set_ylim(-0.1, 1.15)
                ax_gauge.set_aspect("equal")
                ax_gauge.axis("off")

                st.pyplot(fig_gauge, use_container_width=True)
                plt.close(fig_gauge)

           with result_col3:

                  st.markdown("### ℹ️ What this means?")

                  st.info(f"There is a {churn_probability:.2f}% estimated ""chance that this customer will churn in the future.")
        
else:
    st.title("📊Model Performance")
    st.markdown("""<h3>Evaluate our churn prediction model</h3>""",unsafe_allow_html=True)
    st.markdown("---")
    col1,col2,col3,col4,col5 = st.columns(5)

 
    cards = [
          ("🎯", "Accuracy","79.46", "bluemp-card", "purplemp-icon"),
          ("✅", "Precision", "63.67%", "greenmp-card", "greenmp-icon"),
          ("🔁", "Recall", "52.94%", "redmp-card", "redmp-icon"),
          ("⭐", "F1-Score", "57.81%", "yellow-card", "yellowmp-icon"),
          ("🏆","ROC-AUC","83.56","lightgreymp-card","lightgreymp-icon")
            ]

    for col, card in zip([col1, col2, col3, col4,col5], cards):
       icon, label, value, card_color, icon_color = card

       with col:
          st.markdown(f"""
          <div class="mpkpi-card {card_color}">
            <div class="mpkpi-icon {icon_color}">{icon}</div>
            <div>
                <div class="mpkpi-label">{label}</div>
                <div class="mpkpi-value">{value}</div>
            </div>
          </div>
          """, unsafe_allow_html=True)

    st.subheader("📊 Performance Comparison")

    metrics = ["Accuracy", "Precision", "Recall", "F1-Score", "ROC-AUC"]

    logistic_values = [80.53, 65.06, 57.75, 61.19, 83.59]
    random_forest_values = [78.18, 61.06, 49.47, 54.65, 81.21]

    x = np.arange(len(metrics))
    width = 0.35

    fig, ax = plt.subplots(figsize=(12, 5))

    bars1 = ax.bar(
        x - width/2,
        logistic_values,
        width,
        label="Logistic Regression",
        color="#2563EB"
    )

    bars2 = ax.bar(
        x + width/2,
        random_forest_values,
        width,
        label="Random Forest",
        color="#F59E0B"
    )

    ax.set_ylabel("Performance (%)")
    ax.set_xticks(x)
    ax.set_xticklabels(metrics)
    ax.set_ylim(0, 100)
    ax.legend()

    ax.bar_label(bars1, fmt="%.1f%%", padding=3)
    ax.bar_label(bars2, fmt="%.1f%%", padding=3)

    ax.grid(axis="y", alpha=0.2)
    ax.set_axisbelow(True)

    st.pyplot(fig)
    plt.close(fig)

    col1_cm,col2_cm = st.columns([1,1])
    with col1_cm:
           with st.container(border=True):
              st.subheader("🔷 Confusion Matrix")
              cm_df = pd.read_csv(
              os.path.join(
                         project_root,
                         "reports",
                          "visualizations",
                          "confusion_matrix.csv"
                                  ),
                              index_col=0
                             )

              fig, ax = plt.subplots(figsize=(4, 3), constrained_layout=True)

              sns.heatmap(
                      cm_df,
                      annot=True,
                      fmt="d",
                      cmap="Blues",
                      linewidths=1,
                      linecolor="white",
                      cbar_kws={"shrink":0.75},
                      ax=ax
                 )

              ax.set_xlabel("Predicted Label")
              ax.set_ylabel("Actual Label")

              st.pyplot(fig,use_container_width=True)
              plt.close(fig)
    with col2_cm:
        with st.container(border=True):
           st.subheader("💡 Key Takeaway")

           st.markdown("""
                    <div style="
                    background-color: #E8F1FF;
                    padding: 30px;
                    border-radius: 12px;
                    min-height: 150px;
                    display: flex;
                    align-items: center;
                    font-size: 17px;
                    color: #102041;
                                   ">
                          Our model achieves <b>79.46% accuracy</b>
                          with a strong <b>ROC-AUC of 83.56%</b>.
                           </div>
                       """, unsafe_allow_html=True)