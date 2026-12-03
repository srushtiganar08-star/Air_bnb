import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# -----------------------------------
# PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="Airbnb Analysis Dashboard",
    page_icon="🏡",
    layout="wide"
)

# -----------------------------------
# CUSTOM CSS
# -----------------------------------

st.markdown("""
<style>
.main {
    background-color: #F5F7FA;
}

h1 {
    color: #173F35;
}

h2, h3 {
    color: #245C4A;
}

[data-testid="stMetric"] {
    background-color: white;
    padding: 15px;
    border-radius: 10px;
    border: 1px solid #E0E5E2;
}
</style>
""", unsafe_allow_html=True)


# -----------------------------------
# TITLE
# -----------------------------------

st.title("🏡 Airbnb Data Analysis Dashboard")

st.markdown(
    "### Explore Airbnb Listings, Pricing, Hosts and Customer Reviews"
)

st.markdown("---")


# -----------------------------------
# LOAD DATASET
# -----------------------------------

uploaded_file = st.sidebar.file_uploader(
    "Upload Airbnb CSV Dataset",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    st.info("Please upload your Airbnb_Open_Data.csv dataset.")
    st.stop()


# -----------------------------------
# DATA CLEANING
# -----------------------------------

df.columns = df.columns.str.strip()

df = df.loc[:, ~df.columns.duplicated()].copy()

df = df.rename(columns={
    'NAME': 'name',
    'host id': 'host_id',
    'host name': 'host_name',
    'neighbourhood group': 'neighbourhood_group',
    'room type': 'room_type',
    'Construction year': 'Construction_year',
    'service fee': 'service_fee',
    'minimum nights': 'minimum_nights',
    'number of reviews': 'number_of_reviews',
    'last review': 'last_review',
    'reviews per month': 'reviews_per_month',
    'review rate number': 'review_rate_number',
    'calculated host listings count': 'calculated_host_listings_count',
    'availability 365': 'availability_365'
})

# Convert price columns

for col in ['price', 'service_fee']:
    if col in df.columns:
        df[col] = pd.to_numeric(
            df[col].astype(str).str.replace(
                r'[$,]', '', regex=True
            ),
            errors='coerce'
        )

# Convert date

if 'last_review' in df.columns:
    df['last_review'] = pd.to_datetime(
        df['last_review'],
        errors='coerce'
    )

    df['Year'] = df['last_review'].dt.year
    df['Month'] = df['last_review'].dt.month

# Convert numeric columns

numeric_columns = [
    'price',
    'service_fee',
    'minimum_nights',
    'number_of_reviews',
    'reviews_per_month',
    'review_rate_number',
    'calculated_host_listings_count',
    'availability_365',
    'Construction_year'
]

for col in numeric_columns:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors='coerce')

# Fill missing values

for col in df.columns:
    if df[col].dtype == 'object':
        df[col] = df[col].fillna('unknown')
    elif pd.api.types.is_numeric_dtype(df[col]):
        df[col] = df[col].fillna(df[col].median())

# -----------------------------------
# SIDEBAR FILTERS
# -----------------------------------

st.sidebar.header("🔍 Dashboard Filters")

filtered_df = df.copy()

if 'neighbourhood_group' in df.columns:

    locations = sorted(
        df['neighbourhood_group'].dropna().unique()
    )

    selected_location = st.sidebar.multiselect(
        "Select Location",
        locations,
        default=locations
    )

    filtered_df = filtered_df[
        filtered_df['neighbourhood_group'].isin(
            selected_location
        )
    ]

if 'room_type' in df.columns:

    rooms = sorted(df['room_type'].dropna().unique())

    selected_room = st.sidebar.multiselect(
        "Select Room Type",
        rooms,
        default=rooms
    )

    filtered_df = filtered_df[
        filtered_df['room_type'].isin(selected_room)
    ]

if 'price' in df.columns and not filtered_df.empty:

    min_price = float(filtered_df['price'].min())
    max_price = float(filtered_df['price'].max())

    if min_price < max_price:

        price_range = st.sidebar.slider(
            "Select Price Range",
            min_value=min_price,
            max_value=max_price,
            value=(min_price, max_price)
        )

        filtered_df = filtered_df[
            filtered_df['price'].between(
                price_range[0],
                price_range[1]
            )
        ]


if filtered_df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()


# -----------------------------------
# KPI DASHBOARD
# -----------------------------------

st.subheader("📊 Overall Airbnb Statistics")

col1, col2, col3, col4, col5 = st.columns(5)

total_listings = len(filtered_df)

avg_price = (
    filtered_df['price'].mean()
    if 'price' in filtered_df else 0
)

avg_availability = (
    filtered_df['availability_365'].mean()
    if 'availability_365' in filtered_df else 0
)

total_hosts = (
    filtered_df['host_id'].nunique()
    if 'host_id' in filtered_df else 0
)

total_reviews = (
    filtered_df['number_of_reviews'].sum()
    if 'number_of_reviews' in filtered_df else 0
)

col1.metric("Total Listings", f"{total_listings:,}")

col2.metric("Average Price", f"${avg_price:,.2f}")

col3.metric(
    "Average Availability",
    f"{avg_availability:.1f} Days"
)

col4.metric("Total Hosts", f"{total_hosts:,}")

col5.metric("Total Reviews", f"{total_reviews:,.0f}")

st.markdown("---")


# -----------------------------------
# 1. LOCATION & LISTINGS ANALYSIS
# -----------------------------------

st.header("📍 1. Location & Listings Analysis")

if 'neighbourhood_group' in filtered_df.columns:

    col1, col2 = st.columns(2)

    with col1:

        location_count = (
            filtered_df['neighbourhood_group']
            .value_counts()
            .head(10)
            .reset_index()
        )

        location_count.columns = [
            'Location', 'Listings'
        ]

        fig = px.bar(
            location_count,
            x='Location',
            y='Listings',
            title="Airbnb Listings Across Locations",
            color='Listings',
            color_continuous_scale='Greens'
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        if 'room_type' in filtered_df.columns:

            room_location = (
                filtered_df.groupby(
                    ['neighbourhood_group', 'room_type']
                ).size().reset_index(name='Listings')
            )

            fig = px.bar(
                room_location,
                x='neighbourhood_group',
                y='Listings',
                color='room_type',
                title="Room Types Across Locations",
                barmode='group'
            )

            st.plotly_chart(fig, use_container_width=True)


# -----------------------------------
# 2. PRICING ANALYSIS
# -----------------------------------

st.header("💰 2. Pricing Analysis")

if 'price' in filtered_df.columns:

    col1, col2 = st.columns(2)

    with col1:

        if 'neighbourhood' in filtered_df.columns:

            avg_neighbourhood = (
                filtered_df.groupby('neighbourhood')['price']
                .mean()
                .nlargest(10)
                .reset_index()
            )

            fig = px.bar(
                avg_neighbourhood,
                x='neighbourhood',
                y='price',
                title="Top 10 Neighbourhoods by Average Price",
                color='price',
                color_continuous_scale='Viridis'
            )

            st.plotly_chart(fig, use_container_width=True)

    with col2:

        if 'room_type' in filtered_df.columns:

            room_price = (
                filtered_df.groupby('room_type')['price']
                .mean()
                .reset_index()
            )

            fig = px.bar(
                room_price,
                x='room_type',
                y='price',
                color='room_type',
                title="Average Price by Room Type"
            )

            st.plotly_chart(fig, use_container_width=True)

    fig = px.histogram(
        filtered_df,
        x='price',
        nbins=40,
        title="Airbnb Price Distribution",
        color_discrete_sequence=['#287A57']
    )

    st.plotly_chart(fig, use_container_width=True)


# -----------------------------------
# 3. AVAILABILITY TRENDS
# -----------------------------------

st.header("📅 3. Availability Trends")

if 'availability_365' in filtered_df.columns:

    col1, col2 = st.columns(2)

    with col1:

        fig = px.histogram(
            filtered_df,
            x='availability_365',
            nbins=30,
            title="Listing Availability Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        if 'Month' in filtered_df.columns:

            monthly_availability = (
                filtered_df.groupby('Month')['availability_365']
                .mean()
                .reset_index()
            )

            fig = px.bar(
                monthly_availability,
                x='Month',
                y='availability_365',
                title="Average Availability by Month",
                color='availability_365',
                color_continuous_scale='Greens'
            )

            st.plotly_chart(fig, use_container_width=True)

if 'Year' in filtered_df.columns:

    yearly_listings = (
        filtered_df.groupby('Year')
        .size()
        .reset_index(name='Listings')
    )

    fig = px.line(
        yearly_listings,
        x='Year',
        y='Listings',
        markers=True,
        title="Airbnb Listings by Review Year"
    )

    st.plotly_chart(fig, use_container_width=True)


# -----------------------------------
# 4. HOST ANALYSIS
# -----------------------------------

st.header("👤 4. Host Analysis")

col1, col2 = st.columns(2)

with col1:

    if 'host_name' in filtered_df.columns:

        top_hosts = (
            filtered_df['host_name']
            .value_counts()
            .head(10)
            .reset_index()
        )

        top_hosts.columns = ['Host', 'Listings']

        fig = px.bar(
            top_hosts,
            x='Host',
            y='Listings',
            title="Top 10 Hosts by Listings",
            color='Listings'
        )

        st.plotly_chart(fig, use_container_width=True)

with col2:

    if (
        'host_identity_verified' in filtered_df.columns
        and 'review_rate_number' in filtered_df.columns
    ):

        verification = (
            filtered_df.groupby('host_identity_verified')
            ['review_rate_number']
            .mean()
            .reset_index()
        )

        fig = px.bar(
            verification,
            x='host_identity_verified',
            y='review_rate_number',
            title="Review Rating by Host Verification"
        )

        st.plotly_chart(fig, use_container_width=True)


# -----------------------------------
# 5. CUSTOMER PREFERENCES
# -----------------------------------

st.header("❤️ 5. Customer Preferences")

col1, col2 = st.columns(2)

with col1:

    if 'room_type' in filtered_df.columns:

        room_count = (
            filtered_df['room_type']
            .value_counts()
            .reset_index()
        )

        room_count.columns = ['Room Type', 'Count']

        fig = px.pie(
            room_count,
            names='Room Type',
            values='Count',
            title="Customer Room Type Preferences",
            hole=0.4
        )

        st.plotly_chart(fig, use_container_width=True)

with col2:

    if (
        'room_type' in filtered_df.columns
        and 'number_of_reviews' in filtered_df.columns
    ):

        room_reviews = (
            filtered_df.groupby('room_type')
            ['number_of_reviews']
            .mean()
            .reset_index()
        )

        fig = px.bar(
            room_reviews,
            x='room_type',
            y='number_of_reviews',
            title="Average Reviews by Room Type"
        )

        st.plotly_chart(fig, use_container_width=True)

if (
    'neighbourhood' in filtered_df.columns
    and 'number_of_reviews' in filtered_df.columns
):

    popular_locations = (
        filtered_df.groupby('neighbourhood')
        ['number_of_reviews']
        .sum()
        .nlargest(10)
        .reset_index()
    )

    fig = px.bar(
        popular_locations,
        x='neighbourhood',
        y='number_of_reviews',
        title="Top 10 Popular Neighbourhoods by Reviews"
    )

    st.plotly_chart(fig, use_container_width=True)


# -----------------------------------
# 6. ANOMALY DETECTION & OUTLIERS
# -----------------------------------

st.header("🚨 6. Anomaly Detection and Outliers")

if 'price' in filtered_df.columns:

    fig = px.box(
        filtered_df,
        y='price',
        title="Airbnb Price Outlier Detection",
        color_discrete_sequence=['#27845B']
    )

    st.plotly_chart(fig, use_container_width=True)

    q1 = filtered_df['price'].quantile(0.25)
    q3 = filtered_df['price'].quantile(0.75)

    iqr = q3 - q1

    lower_limit = q1 - 1.5 * iqr
    upper_limit = q3 + 1.5 * iqr

    outliers = filtered_df[
        (filtered_df['price'] < lower_limit) |
        (filtered_df['price'] > upper_limit)
    ]

    st.metric("Number of Price Outliers", f"{len(outliers):,}")


# -----------------------------------
# 7. REVIEWS & RATINGS ANALYSIS
# -----------------------------------

st.header("⭐ 7. Reviews and Rating Analysis")

if (
    'price' in filtered_df.columns
    and 'review_rate_number' in filtered_df.columns
):

    fig = px.scatter(
        filtered_df,
        x='price',
        y='review_rate_number',
        title="Price vs Review Rating",
        opacity=0.5,
        color='review_rate_number',
        color_continuous_scale='Viridis'
    )

    st.plotly_chart(fig, use_container_width=True)

col1, col2 = st.columns(2)

with col1:

    if (
        'neighbourhood' in filtered_df.columns
        and 'review_rate_number' in filtered_df.columns
    ):

        ratings = (
            filtered_df.groupby('neighbourhood')
            ['review_rate_number']
            .mean()
            .nlargest(10)
            .reset_index()
        )

        fig = px.bar(
            ratings,
            x='neighbourhood',
            y='review_rate_number',
            title="Top 10 Neighbourhoods by Rating"
        )

        st.plotly_chart(fig, use_container_width=True)

with col2:

    if (
        'host_name' in filtered_df.columns
        and 'number_of_reviews' in filtered_df.columns
    ):

        host_reviews = (
            filtered_df.groupby('host_name')
            ['number_of_reviews']
            .sum()
            .nlargest(10)
            .reset_index()
        )

        fig = px.bar(
            host_reviews,
            x='host_name',
            y='number_of_reviews',
            title="Top 10 Hosts by Total Reviews"
        )

        st.plotly_chart(fig, use_container_width=True)


# -----------------------------------
# DATA TABLE
# -----------------------------------

st.markdown("---")

st.header("📋 Airbnb Dataset")

st.dataframe(
    filtered_df,
    use_container_width=True
)


# -----------------------------------
# DOWNLOAD CLEANED DATA
# -----------------------------------

csv = filtered_df.to_csv(index=False).encode('utf-8')

st.download_button(
    label="⬇️ Download Cleaned Dataset",
    data=csv,
    file_name="Airbnb_Cleaned_Data.csv",
    mime="text/csv"
)


# -----------------------------------
# FOOTER
# -----------------------------------

st.markdown("---")

st.markdown(
    "<center>🏡 Airbnb Data Analysis Project | "
    "Created using Python & Streamlit</center>",
    unsafe_allow_html=True
)
