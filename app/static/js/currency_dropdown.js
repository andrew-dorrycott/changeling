class CurrencyDropDown extends React.Component {
  constructor(props) {
    super(props);
    this.state = {
      error: null,
      results: null,
    };
  }

  componentDidMount() {
    // Couldn't get React's request to import without erroring
    var request = new XMLHttpRequest();

    request.open("GET", "/v1/currency");
    request.setRequestHeader("Accept", "application/json")

    request.onload = () => {
      if (request.status >= 200 && request.status < 400) {
        this.state.results = JSON.parse(request.responseText);
      } else {
        this.state.error = "Something broke";
      }
    };

    request.onerror = () => {
      this.state.error = "Total implosion";
    };

    request.send();
  }

  render() {
    if (this.state.results) {
      return "Loading...";
    }

    // return React.createElement(
    //   "select",
    //   {},
    //   ""
    // );
  }
}

ReactDOM.render(
  React.createElement(CurrencyDropDown), document.querySelector("#calculate")
);
